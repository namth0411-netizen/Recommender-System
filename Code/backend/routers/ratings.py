"""Router /ratings.  Người phụ trách: TV3 (Nguyễn Thanh Liêm)."""
from fastapi import APIRouter, HTTPException, Query
from backend.schemas import RatingIn, RatingOut
from backend.services.recommender import get_service
from backend.database.db import get_conn

router = APIRouter(prefix="/ratings", tags=["ratings"])

# TODO(TV3): POST "" -> lưu rating (1–5), kiểm tra user/phim tồn tại,
#            sau đó gọi get_service().add_rating(...) để cập nhật mô hình ngay (Live Retrain)

