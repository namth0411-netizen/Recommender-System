"""Popularity-based (baseline): điểm trung bình có trọng số theo số lượt rating  Người phụ trách: TV2 (Phạm Viết Thắng)."""
from __future__ import annotations

import numpy as np

from . import config
from .base import BaseRecommender


class PopularityRecommender(BaseRecommender):
    name = "popularity"
    label = "Popularity-based"

    def __init__(self) -> None:
        super().__init__()
        # TODO: nhận tham số từ config

    # TODO: cài đặt fit / score_all / rating_predictions / update_user (xem base.py)


def train_popularity(ratings, item_ids=None) -> PopularityRecommender:
    # TODO(TV2)
    raise NotImplementedError


def recommend_popular(model: PopularityRecommender, user_id: int, top_k: int = 10):
    # TODO(TV2)
    raise NotImplementedError
