"""SVD / Matrix Factorization (số nhân tố ẩn f), cần hỗ trợ cập nhật nhanh khi có rating mới  Người phụ trách: TV1 (Trần Hữu Nam)."""
from __future__ import annotations

import numpy as np
from scipy.sparse.linalg import svds  # hoặc dùng thư viện khác

from . import config
from .base import BaseRecommender


class SVDRecommender(BaseRecommender):
    name = "svd"
    label = "SVD (Matrix Factorization)"

    def __init__(self) -> None:
        super().__init__()
        # TODO: nhận tham số từ config

    # TODO: cài đặt fit / score_all / rating_predictions / update_user (xem base.py)


def train_svd(ratings, item_ids=None, n_factors: int | None = None) -> SVDRecommender:
    # TODO(TV1)
    raise NotImplementedError


def recommend_svd(model: SVDRecommender, user_id: int, top_k: int = 10):
    # TODO(TV1)
    raise NotImplementedError
