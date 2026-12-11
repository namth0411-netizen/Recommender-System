"""Cầu nối backend <-> module AI.  Người phụ trách: TV3 phối hợp TV1."""
from __future__ import annotations

from ai_engine.data_loader import load_movielens
from ai_engine.recommender_service import RecommenderService
from backend.database.db import read_ratings_frame


def build_service() -> RecommenderService:
    """Dựng các mô hình từ rating đang có trong database."""
    # TODO(TV3)
    raise NotImplementedError


def get_service() -> RecommenderService:
    """Trả về service dùng chung (tạo lần đầu nếu chưa có)."""
    # TODO(TV3)
    raise NotImplementedError
