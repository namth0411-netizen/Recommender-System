"""SQLite: bảng users, movies, ratings.  Người phụ trách: TV3 (Nguyễn Thanh Liêm).

Lần chạy đầu tiên tự nạp MovieLens 100K (u.data, u.item) và poster (data/movie_posters.csv nếu có).
"""
from __future__ import annotations

import csv
import json
import os
import sqlite3
import time
from contextlib import contextmanager
from pathlib import Path

import pandas as pd

from ai_engine import config
from ai_engine.data_loader import GENRES, load_movielens, preprocess_ratings

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    source TEXT NOT NULL CHECK(source IN ('movielens', 'web')),
    created_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS movies (
    movie_id INTEGER PRIMARY KEY CHECK(movie_id > 0),
    title TEXT NOT NULL CHECK(length(trim(title)) > 0),
    release_date TEXT,
    genres TEXT NOT NULL,
    poster_url TEXT
);

CREATE TABLE IF NOT EXISTS ratings (
    user_id INTEGER NOT NULL REFERENCES users(user_id),
    movie_id INTEGER NOT NULL REFERENCES movies(movie_id),
    rating INTEGER NOT NULL CHECK(typeof(rating) = 'integer' AND rating BETWEEN 1 AND 5),
    timestamp INTEGER NOT NULL,
    PRIMARY KEY (user_id, movie_id)
);

CREATE INDEX IF NOT EXISTS idx_ratings_movie ON ratings(movie_id);
CREATE INDEX IF NOT EXISTS idx_ratings_user_ts ON ratings(user_id, timestamp DESC);
"""


def db_path() -> Path:
    """Đường dẫn file SQLite (biến môi trường APP_DB_PATH, mặc định data/app.db)."""
    env_path = os.environ.get("APP_DB_PATH")
    if env_path:
        return Path(env_path)
    return config.ROOT / "data" / "app.db"


def _ml100k_dir() -> Path:
    env_dir = os.environ.get("ML100K_DIR")
    if env_dir:
        return Path(env_dir)
    return config.DATA_DIR


def _posters_csv_path() -> Path:
    env_csv = os.environ.get("MOVIE_POSTERS_CSV")
    if env_csv:
        return Path(env_csv)
    return config.ROOT / "data" / "movie_posters.csv"


@contextmanager
def get_conn():
    """Mở kết nối, commit khi xong, luôn đóng kết nối."""
    path = db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def row_to_movie(row: sqlite3.Row) -> dict:
    raw_genres = row["genres"]
    genres = json.loads(raw_genres) if isinstance(raw_genres, str) else list(raw_genres)
    return {
        "movie_id": int(row["movie_id"]),
        "title": str(row["title"]),
        "release_date": row["release_date"] or None,
        "genres": genres,
        "poster_url": row["poster_url"] or None,
    }


def _load_poster_map(csv_path: Path) -> dict[int, str]:
    poster_map: dict[int, str] = {}
    if not csv_path.exists():
        return poster_map
    with csv_path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            raw_id = (row.get("movie_id") or "").strip()
            url = (row.get("poster_url") or "").strip()
            if raw_id and url:
                poster_map[int(raw_id)] = url
    return poster_map


def _resolve_poster_url(movie_id: int, csv_posters: dict[int, str]) -> str | None:
    local_img = config.ROOT / "frontend" / "public" / "posters" / f"{movie_id}.jpg"
    if local_img.exists():
        return f"/posters/{movie_id}.jpg"
    return csv_posters.get(movie_id)


def init_db() -> None:
    """Tạo bảng và nạp dữ liệu nếu database còn trống."""
    with get_conn() as conn:
        conn.executescript(SCHEMA_SQL)
        if conn.execute("SELECT COUNT(*) FROM movies").fetchone()[0] != 0:
            return

        data_dir = _ml100k_dir()
        if not ((data_dir / "u.data").exists() and (data_dir / "u.item").exists()):
            return

        raw_ratings, movies_df = load_movielens(data_dir)
        # Giữ đủ 1.682 phim và 100.000 rating trong DB; chỉ lọc khi nạp vào AI
        ratings_df = preprocess_ratings(raw_ratings, min_movie_ratings=1)
        csv_posters = _load_poster_map(_posters_csv_path())
        now_ts = int(time.time())

        movie_rows = []
        for rec in movies_df.itertuples(index=False):
            mid = int(rec.item_id)
            rel_date = None if pd.isna(rec.release_date) else str(rec.release_date).strip() or None
            genres_json = json.dumps(list(rec.genres), ensure_ascii=False)
            movie_rows.append((mid, str(rec.title), rel_date, genres_json, _resolve_poster_url(mid, csv_posters)))

        conn.executemany(
            "INSERT INTO movies (movie_id, title, release_date, genres, poster_url) VALUES (?, ?, ?, ?, ?)",
            movie_rows,
        )

        user_ids = sorted(int(u) for u in ratings_df["user_id"].unique())
        conn.executemany(
            "INSERT OR IGNORE INTO users (user_id, source, created_at) VALUES (?, 'movielens', ?)",
            [(uid, now_ts) for uid in user_ids],
        )

        rating_rows = [
            (int(u), int(i), int(r), int(ts))
            for u, i, r, ts in zip(
                ratings_df["user_id"],
                ratings_df["item_id"],
                ratings_df["rating"],
                ratings_df["timestamp"],
            )
        ]
        conn.executemany(
            "INSERT OR REPLACE INTO ratings (user_id, movie_id, rating, timestamp) VALUES (?, ?, ?, ?)",
            rating_rows,
        )


def read_ratings_frame() -> pd.DataFrame:
    """Đọc toàn bộ rating thành DataFrame (user_id, item_id, rating, timestamp)."""
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT user_id, movie_id AS item_id, rating, timestamp FROM ratings"
        ).fetchall()
    if not rows:
        return pd.DataFrame(columns=["user_id", "item_id", "rating", "timestamp"])
    return pd.DataFrame(
        [(int(r["user_id"]), int(r["item_id"]), int(r["rating"]), int(r["timestamp"])) for r in rows],
        columns=["user_id", "item_id", "rating", "timestamp"],
    )


def read_movies_frame() -> pd.DataFrame:
    """Đọc toàn bộ phim kèm 19 cột nhị phân thể loại."""
    cols = ["item_id", "title", "release_date", "genres", "poster_url"] + GENRES
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT movie_id, title, release_date, genres, poster_url FROM movies ORDER BY movie_id"
        ).fetchall()
    if not rows:
        return pd.DataFrame(columns=cols)

    records = []
    for row in rows:
        genres = json.loads(row["genres"]) if isinstance(row["genres"], str) else list(row["genres"])
        gset = set(genres)
        entry = {
            "item_id": int(row["movie_id"]),
            "title": str(row["title"]),
            "release_date": row["release_date"] or None,
            "genres": genres,
            "poster_url": row["poster_url"] or None,
        }
        for g in GENRES:
            entry[g] = 1 if g in gset else 0
        records.append(entry)
    return pd.DataFrame(records, columns=cols)
