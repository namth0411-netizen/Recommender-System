"""Điều phối các mô hình cho backend + Live Retrain.  Người phụ trách: TV1 (Trần Hữu Nam) phối hợp TV3.

- Fit các mô hình (cf, svd, popularity, content) trên toàn bộ dữ liệu hiện có (chế độ phục vụ website).
- ratings đưa vào phải đã qua preprocess_ratings() (đã loại phim dưới 5 rating).
- recommend(): Top K theo mô hình được chọn; user chưa có rating thì dự phòng bằng Popularity (fallback = True).
- add_rating(): đưa rating mới vào mọi mô hình ngay (Live Retrain) để trang Gợi ý thay đổi liền.
Mô hình nào chưa được cài đặt (NotImplementedError) hoặc lỗi khi huấn luyện thì bỏ qua, không làm sập service;
cắm thêm khi nhóm bàn giao.
Benchmark KHÔNG dùng service này: run_benchmark.py chạy riêng trên tập train/test cố định.
"""
from __future__ import annotations

import warnings

import pandas as pd

from .content_based import ContentBased
from .popularity import PopularityRecommender
from .svd_model import SVDRecommender
from .user_knn import UserKNN

MODEL_CLASSES = {"cf": UserKNN, "svd": SVDRecommender, "popularity": PopularityRecommender, "content": ContentBased}


class RecommenderService:
    def __init__(self, ratings: pd.DataFrame, movies: pd.DataFrame) -> None:
        self.movies = movies
        item_ids = sorted(int(i) for i in movies.item_id)
        self.models: dict = {}
        for key, cls in MODEL_CLASSES.items():
            try:
                self.models[key] = cls().fit(ratings, item_ids, movies)
            except NotImplementedError:
                warnings.warn(f"Mô hình '{key}' chưa được cài đặt, tạm bỏ qua.")
            except Exception as e:  # mô hình viết dở của người khác không được làm sập service
                warnings.warn(f"Mô hình '{key}' lỗi khi huấn luyện ({type(e).__name__}: {e}), tạm bỏ qua.")

    def available_models(self) -> list[str]:
        return list(self.models)

    def recommend(self, user_id: int, model: str = "cf", top_k: int | None = None) -> dict:
        """Trả về {"model", "requested_model", "fallback", "items": [(item_id, score), ...]}."""
        if model not in self.models:
            raise ValueError(f"Mô hình '{model}' không khả dụng. Đang có: {self.available_models()}")
        used, fallback = model, False
        if not self.models[model].has_history(user_id):           # user mới / chưa có rating (cold-start)
            fallback = True
            if "popularity" in self.models:
                used = "popularity"
        items = self.models[used].recommend(user_id, top_k)
        if not items and used != "popularity" and "popularity" in self.models:   # mô hình không gợi ý được gì
            used, fallback = "popularity", True
            items = self.models[used].recommend(user_id, top_k)
        return {"model": used, "requested_model": model, "fallback": fallback, "items": items}

    def add_rating(self, user_id: int, item_id: int, rating: float) -> None:
        for m in self.models.values():
            m.update_user(user_id, item_id, rating)
