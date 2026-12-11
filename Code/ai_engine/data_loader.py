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
    """Trả về (ratings, movies).
    ratings: user_id, item_id, rating, timestamp
    movies : item_id, title, release_date, video_release_date, imdb_url, 19 cột thể loại, genres (list)
    """
    # TODO(TV1)
    raise NotImplementedError


def inspect_dataset(ratings: pd.DataFrame, movies: pd.DataFrame, verbose: bool = True) -> dict:
    """In và trả về thống kê: số user, phim, rating, miền rating, độ thưa, dữ liệu thiếu/trùng."""
    # TODO(TV1)
    raise NotImplementedError


def preprocess_ratings(ratings: pd.DataFrame, min_movie_ratings: int | None = None) -> pd.DataFrame:
    """Bỏ bản ghi trùng/lỗi, lọc phim có quá ít rating (không cần lọc user: mỗi user có >= 20 rating)."""
    # TODO(TV1)
    raise NotImplementedError


def build_user_item_matrix(ratings: pd.DataFrame) -> pd.DataFrame:
    """Ma trận User–Item (hàng = user, cột = phim, ô chưa đánh giá để trống)."""
    # TODO(TV1)
    raise NotImplementedError


def train_test_split_per_user(ratings: pd.DataFrame, test_ratio: float | None = None,
                              seed: int | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Chia train/test 80/20 theo từng user, cố định seed. Dùng chung cho mọi mô hình (TV1 + TV2 thống nhất)."""
    # TODO(TV1, TV2)
    raise NotImplementedError


def genre_matrix(movies: pd.DataFrame, item_ids: list[int]) -> np.ndarray:
    """Ma trận thể loại (số phim x 19) theo đúng thứ tự item_ids (dùng cho Content-Based)."""
    # TODO(TV1)
    raise NotImplementedError
