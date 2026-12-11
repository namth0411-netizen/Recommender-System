"""Điều phối các mô hình cho backend + Live Retrain.  Người phụ trách: TV1 (Trần Hữu Nam) phối hợp TV3.

- Fit 4 mô hình (cf, svd, popularity, content) trên toàn bộ dữ liệu hiện có.
- recommend(): Top K theo mô hình được chọn; user chưa có rating thì dự phòng bằng Popularity (fallback = True).
- add_rating(): đưa rating mới vào mọi mô hình ngay (Live Retrain) để trang Gợi ý thay đổi liền.
"""
from __future__ import annotations

import pandas as pd

from . import config
from .content_based import ContentBased
from .popularity import PopularityRecommender
from .svd_model import SVDRecommender
from .user_knn import UserKNN

MODEL_CLASSES = {"cf": UserKNN, "svd": SVDRecommender, "popularity": PopularityRecommender, "content": ContentBased}


class RecommenderService:
    def __init__(self, ratings: pd.DataFrame, movies: pd.DataFrame) -> None:
        # TODO(TV1): fit các mô hình trong MODEL_CLASSES
        raise NotImplementedError

    def recommend(self, user_id: int, model: str = "cf", top_k: int | None = None) -> dict:
        """Trả về {"model", "requested_model", "fallback", "items": [(item_id, score), ...]}."""
        # TODO(TV1)
        raise NotImplementedError

    def add_rating(self, user_id: int, item_id: int, rating: float) -> None:
        # TODO(TV1): gọi update_user của từng mô hình
        raise NotImplementedError
