"""SQLite: bảng users, movies, ratings.  Người phụ trách: TV3 (Nguyễn Thanh Liêm).

Lần chạy đầu tiên tự nạp MovieLens 100K (u.data, u.item) và poster (data/movie_posters.csv nếu có).
Bảng gợi ý: users(user_id, source, created_at) · movies(movie_id, title, release_date, genres, poster_url) ·
            ratings(user_id, movie_id, rating, timestamp)
"""
from __future__ import annotations

import csv
import os
import sqlite3
import time
from contextlib import contextmanager
from pathlib import Path

import pandas as pd

from ai_engine import config
from ai_engine.data_loader import load_movielens, preprocess_ratings


def db_path() -> Path:
    """Đường dẫn file SQLite (biến môi trường APP_DB_PATH, mặc định data/app.db)."""
    # TODO(TV3)
    raise NotImplementedError


@contextmanager
def get_conn():
    """Mở kết nối, commit khi xong, luôn đóng kết nối."""
    # TODO(TV3)
    raise NotImplementedError
    yield


def init_db() -> None:
    """Tạo bảng và nạp dữ liệu nếu database còn trống."""
    # TODO(TV3)
    raise NotImplementedError


def read_ratings_frame() -> pd.DataFrame:
    """Đọc toàn bộ rating thành DataFrame (user_id, item_id, rating) cho module AI."""
    # TODO(TV3)
    raise NotImplementedError
