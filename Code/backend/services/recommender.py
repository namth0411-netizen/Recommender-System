"""Cầu nối backend <-> module AI.  Người phụ trách: TV3 phối hợp TV1."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from ai_engine.data_loader import preprocess_ratings
from ai_engine.recommender_service import RecommenderService
from backend.database.db import db_path, get_conn, read_movies_frame, read_ratings_frame

_cached_service: RecommenderService | None = None
_cached_db_path: Path | None = None


def _prepare_serving_ratings(ratings_raw: pd.DataFrame) -> pd.DataFrame:
    if ratings_raw.empty:
        return ratings_raw

    ratings_clean = preprocess_ratings(ratings_raw)
    if ratings_clean.empty:
        return preprocess_ratings(ratings_raw, min_movie_ratings=1)

    with get_conn() as conn:
        web_users = {
            int(r["user_id"])
            for r in conn.execute("SELECT user_id FROM users WHERE source = 'web'").fetchall()
        }
    if not web_users:
        return ratings_clean

    # Giữ lại rating của user web (kể cả phim ít rating) sau khi khởi động lại
    web_rows = ratings_raw[ratings_raw["user_id"].isin(web_users)]
    if web_rows.empty:
        return ratings_clean

    merged = pd.concat([ratings_clean, web_rows], ignore_index=True)
    merged = merged.sort_values("timestamp").drop_duplicates(["user_id", "item_id"], keep="last")
    return merged.reset_index(drop=True)


def build_service() -> RecommenderService:
    """Dựng các mô hình từ rating đang có trong database."""
    global _cached_service, _cached_db_path
    movies_df = read_movies_frame()
    ratings_clean = _prepare_serving_ratings(read_ratings_frame())

    svc = RecommenderService(ratings_clean, movies_df)
    _cached_service = svc
    _cached_db_path = db_path().resolve()
    return svc


def get_service() -> RecommenderService:
    """Trả về service dùng chung (tạo lại nếu chưa có hoặc đổi file DB)."""
    current = db_path().resolve()
    if _cached_service is None or _cached_db_path != current:
        return build_service()
    return _cached_service
