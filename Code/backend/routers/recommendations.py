"""Router /recommendations.  Người phụ trách: TV3 (Nguyễn Thanh Liêm)."""
from fastapi import APIRouter, HTTPException, Query
from backend.schemas import ModelName, RecommendationOut, RecommendedMovie
from backend.services.recommender import get_service
from backend.database.db import get_conn

router = APIRouter(prefix="/recommendations", tags=["recommendations"])

# TODO(TV3): GET "/{user_id}?model=cf&top_k=10" -> Top K phim gợi ý (fallback Popularity nếu user chưa có rating)

