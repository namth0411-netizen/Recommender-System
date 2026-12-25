"""Popularity-based (baseline): điểm trung bình có trọng số theo số lượt rating. Người phụ trách: TV2 (Phạm Viết Thắng)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import config
from .base import BaseRecommender


class PopularityRecommender(BaseRecommender):
    name = "popularity"
    label = "Popularity-based"
    predicts_ratings = True

    def __init__(self) -> None:
        super().__init__()
        # Lấy tham số trọng số m (số lượt rating tối thiểu để tin cậy) từ config.py
        # Dùng getattr phòng trường hợp tên biến trong config.py khác nhau
        self.min_votes: float = float(
            getattr(config, "POPULARITY_MIN_VOTES", getattr(config, "MIN_ITEM_RATINGS", 10))
        )
        self.item_counts: np.ndarray | None = None
        self.item_means: np.ndarray | None = None
        self.weighted_scores: np.ndarray | None = None

    def _compute_stats(self) -> None:
        """Tính lại số lượt rating, điểm trung bình và điểm có trọng số (IMDB weighted rating)."""
        mask = self.R > 0
        counts = mask.sum(axis=0).astype(float)
        sums = self.R.sum(axis=0)
        total_ratings = counts.sum()

        # Điểm trung bình toàn tập train (C)
        self.global_mean = float(sums.sum() / total_ratings) if total_ratings > 0 else 3.0

        # Điểm trung bình của từng phim (R); phim chưa có rating nào dùng global_mean
        means = np.where(counts > 0, sums / np.maximum(counts, 1.0), self.global_mean)

        # Công thức IMDB Weighted Rating: (v / (v + m)) * R + (m / (v + m)) * C
        m = self.min_votes
        denom = counts + m
        weighted = np.where(
            denom > 0,
            (counts / np.maximum(denom, 1.0)) * means + (m / np.maximum(denom, 1.0)) * self.global_mean,
            self.global_mean,
        )

        self.item_counts = counts
        self.item_means = means
        self.weighted_scores = weighted

    def fit(
        self,
        ratings: pd.DataFrame,
        item_ids=None,
        movies: pd.DataFrame | None = None,
    ) -> "PopularityRecommender":
        """Huấn luyện trên tập train (cột user_id, item_id, rating). Trả về self."""
        self._build_matrix(ratings, item_ids)
        self._compute_stats()
        return self

    def update_user(self, user_id: int, item_id: int, rating: float) -> None:
        """Live Retrain: đưa rating mới vào ma trận R và cập nhật lại thống kê phổ biến."""
        super().update_user(user_id, item_id, rating)
        self._compute_stats()

    def score_all(self, user_id: int) -> np.ndarray:
        """Trả về mảng điểm xếp hạng phổ biến có trọng số theo đúng thứ tự self.item_ids."""
        if self.weighted_scores is None:
            raise RuntimeError("Mô hình Popularity chưa được huấn luyện. Hãy gọi fit() trước.")
        return self.weighted_scores.copy()

    def rating_predictions(self, user_id: int) -> np.ndarray:
        """Dự đoán rating (thang 1–5, không NaN) bằng rating trung bình của từng phim."""
        if self.item_means is None:
            raise RuntimeError("Mô hình Popularity chưa được huấn luyện. Hãy gọi fit() trước.")
        return self.item_means.copy()


def train_popularity(ratings: pd.DataFrame, item_ids=None) -> PopularityRecommender:
    """Hàm tiện ích khởi tạo và huấn luyện PopularityRecommender."""
    model = PopularityRecommender()
    return model.fit(ratings, item_ids=item_ids)


def recommend_popular(
    model: PopularityRecommender,
    user_id: int,
    top_k: int | None = None,
) -> list[tuple[int, float]]:
    """Hàm tiện ích trả về Top K [(item_id, điểm)], bỏ qua phim user đã đánh giá."""
    k = config.TOP_K if top_k is None else top_k
    return model.recommend(user_id, top_k=k)