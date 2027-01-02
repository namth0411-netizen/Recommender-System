"""Đọc và tiền xử lý MovieLens 100K.  Người phụ trách: TV1 (Trần Hữu Nam).

Nguồn: data/raw/ml-100k/u.data (tab) và u.item (dấu |, latin-1).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from . import config

GENRES = ["unknown", "Action", "Adventure", "Animation", "Children's", "Comedy", "Crime",
          "Documentary", "Drama", "Fantasy", "Film-Noir", "Horror", "Musical", "Mystery",
          "Romance", "Sci-Fi", "Thriller", "War", "Western"]


def load_movielens(data_dir: str | Path | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Trả về (ratings, movies)."""
    d = Path(data_dir) if data_dir else config.DATA_DIR

    ratings = pd.read_csv(d / "u.data", sep="\t",
                          names=["user_id", "item_id", "rating", "timestamp"])

    cols = ["item_id", "title", "release_date", "video_release_date", "imdb_url"] + GENRES
    movies = pd.read_csv(d / "u.item", sep="|", names=cols, encoding="latin-1")

    movies["genres"] = movies[GENRES].apply(
        lambda row: [g for g in GENRES if row[g] == 1], axis=1)
    return ratings, movies


def inspect_dataset(ratings: pd.DataFrame, movies: pd.DataFrame, verbose: bool = True) -> dict:
    """In và trả về thống kê: số user, phim, rating, miền rating, độ thưa, dữ liệu thiếu/trùng."""
    n_users = ratings.user_id.nunique()
    n_movies = len(movies)
    n_ratings = len(ratings)

    stats = {
        "so_user": int(n_users),
        "so_phim": int(n_movies),
        "so_rating": int(n_ratings),
        "rating_min": int(ratings.rating.min()),
        "rating_max": int(ratings.rating.max()),
        "do_thua_%": round(100 * (1 - n_ratings / (n_users * n_movies)), 2),
        "rating_thieu": int(ratings.isna().sum().sum()),
        "cap_user_phim_trung": int(ratings.duplicated(["user_id", "item_id"]).sum()),
    }
    if verbose:
        for k, v in stats.items():
            print(f"{k:22s}: {v}")
    return stats


def preprocess_ratings(ratings: pd.DataFrame, min_movie_ratings: int | None = None) -> pd.DataFrame:
    """Bỏ bản ghi trùng/lỗi, lọc phim có quá ít rating (không cần lọc user: mỗi user có >= 20 rating)."""
    m = config.MIN_MOVIE_RATINGS if min_movie_ratings is None else min_movie_ratings
    r = ratings.dropna(subset=["user_id", "item_id", "rating"])
    r = r.sort_values("timestamp").drop_duplicates(["user_id", "item_id"], keep="last")  # giữ lần chấm mới nhất
    r = r[(r.rating >= config.RATING_MIN) & (r.rating <= config.RATING_MAX)]            # rating hợp lệ 1–5
    if m and m > 1:
        counts = r.item_id.value_counts()
        r = r[r.item_id.isin(counts[counts >= m].index)]                                 # phim có từ m rating trở lên
    return r.reset_index(drop=True)


def build_user_item_matrix(ratings: pd.DataFrame) -> pd.DataFrame:
    """Ma trận User–Item (hàng = user, cột = phim, ô chưa đánh giá để trống)."""
    return ratings.pivot(index="user_id", columns="item_id", values="rating")


def train_test_split_per_user(
    ratings: pd.DataFrame,
    test_ratio: float | None = None,
    seed: int | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Chia train/test 80/20 theo từng user, cố định seed. Dùng chung cho mọi mô hình (TV1 + TV2 thống nhất)."""
    ratio = float(getattr(config, "TEST_RATIO", 0.2) if test_ratio is None else test_ratio)
    rng_seed = int(getattr(config, "RANDOM_SEED", 42) if seed is None else seed)
    rng = np.random.default_rng(rng_seed)

    train_parts = []
    test_parts = []

    for _, group in ratings.groupby("user_id", sort=True):
        idx = group.index.to_numpy().copy()
        rng.shuffle(idx)
        n_test = max(1, int(round(len(idx) * ratio)))
        # Đảm bảo mỗi user luôn còn ít nhất 1 rating trong tập train
        if len(idx) > 1 and n_test >= len(idx):
            n_test = len(idx) - 1
        test_idx = idx[:n_test]
        train_idx = idx[n_test:]
        train_parts.append(ratings.loc[train_idx])
        test_parts.append(ratings.loc[test_idx])

    train = pd.concat(train_parts, ignore_index=True)
    test = pd.concat(test_parts, ignore_index=True)
    return train, test
    

def genre_matrix(movies: pd.DataFrame, item_ids: list[int]) -> np.ndarray:
    """Ma trận thể loại (số phim x 19) theo đúng thứ tự item_ids (dùng cho Content-Based).

    Hàng i ứng với item_ids[i]; cột theo thứ tự GENRES. Phim không có trong movies
    hoặc không có thể loại nào thì hàng toàn 0 (nơi tính cosine cần tránh chia cho 0).
    """
    table = movies.set_index("item_id")[GENRES]
    return table.reindex(item_ids, fill_value=0).to_numpy(dtype=float)
