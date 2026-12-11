"""Router /movies.  Người phụ trách: TV3 (Nguyễn Thanh Liêm)."""
from fastapi import APIRouter, HTTPException, Query

from backend.database.db import get_conn

router = APIRouter(prefix="/movies", tags=["movies"])

# TODO(TV3): GET ""  -> danh sách phim (page, page_size, search, genre)
# TODO(TV3): GET "/{movie_id}" -> chi tiết phim, 404 nếu không có

