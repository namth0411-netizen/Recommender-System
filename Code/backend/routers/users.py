"""Router /users.  Người phụ trách: TV3 (Nguyễn Thanh Liêm)."""
from fastapi import APIRouter, HTTPException, Query

from backend.database.db import get_conn

router = APIRouter(prefix="/users", tags=["users"])

# TODO(TV3): GET ""  -> danh sách user kèm số rating
# TODO(TV3): POST "" -> tạo user mới (nút "+ User mới"), trả 201
# TODO(TV3): GET "/{user_id}/ratings" -> lịch sử rating, 404 nếu user không tồn tại

