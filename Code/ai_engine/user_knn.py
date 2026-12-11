"""User-based Collaborative Filtering (độ tương đồng cosine, k láng giềng)  Người phụ trách: TV1 (Trần Hữu Nam)."""
from __future__ import annotations

import numpy as np

from . import config
from .base import BaseRecommender


class UserKNN(BaseRecommender):
    name = "cf"
    label = "User-based CF"

    def __init__(self) -> None:
        super().__init__()
        # TODO: nhận tham số từ config

    # TODO: cài đặt fit / score_all / rating_predictions / update_user (xem base.py)


def train_cf(ratings, item_ids=None, k: int | None = None) -> UserKNN:
    # TODO(TV1)
    raise NotImplementedError


def recommend_for_user(model: UserKNN, user_id: int, top_k: int = 10):
    # TODO(TV1)
    raise NotImplementedError
