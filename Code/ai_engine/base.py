"""Giao diện chung của mọi mô hình gợi ý (CF, SVD, Popularity, Content-Based).  Người phụ trách: TV1.

Mọi mô hình phải có cùng các hàm dưới đây để recommender_service, evaluation và backend dùng chung.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import config


class BaseRecommender:
    name = "base"            # khóa dùng trong API: cf | svd | popularity | content
    label = "Base"           # tên hiển thị
    predicts_ratings = True  # False nếu điểm không nằm trên thang 1–5 (vd. Content-Based) -> không tính RMSE

    def fit(self, ratings: pd.DataFrame, item_ids=None, movies: pd.DataFrame | None = None):
        """Huấn luyện trên tập train (cột user_id, item_id, rating). item_ids: danh sách mọi phim."""
        raise NotImplementedError

    def update_user(self, user_id: int, item_id: int, rating: float) -> None:
        """Live Retrain: đưa rating mới vào mô hình ngay, user mới (chưa có trong dữ liệu) cũng phải xử lý được."""
        raise NotImplementedError

    def has_history(self, user_id: int) -> bool:
        raise NotImplementedError

    def score_all(self, user_id: int) -> np.ndarray:
        """Điểm cho mọi phim theo thứ tự item_ids (NaN nếu không tính được)."""
        raise NotImplementedError

    def rating_predictions(self, user_id: int) -> np.ndarray | None:
        """Điểm dự đoán thang 1–5 để tính RMSE; None nếu mô hình không dự đoán rating."""
        raise NotImplementedError

    def recommend(self, user_id: int, top_k: int | None = None) -> list[tuple[int, float]]:
        """Top K [(item_id, điểm)], không chứa phim user đã đánh giá."""
        raise NotImplementedError
