"""Content-Based Filtering theo thể loại phim (19 cờ thể loại trong u.item)  Người phụ trách: TV2 (Phạm Viết Thắng)."""
from __future__ import annotations

import numpy as np
from .data_loader import genre_matrix

from . import config
from .base import BaseRecommender


class ContentBased(BaseRecommender):
    name = "content"
    label = "Content-Based (thể loại)"
    predicts_ratings = False  # điểm cosine, không nằm trên thang 1–5

    def __init__(self) -> None:
        super().__init__()
        # TODO: nhận tham số từ config

    # TODO: cài đặt fit / score_all / rating_predictions / update_user (xem base.py)


def recommend_content_based(model: ContentBased, user_id: int, top_k: int = 10):
    # TODO(TV2)
    raise NotImplementedError
