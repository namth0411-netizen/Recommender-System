"""Router /ratings.  Người phụ trách: TV3 (Nguyễn Thanh Liêm)."""
import logging
import time

from fastapi import APIRouter, HTTPException

from backend.database.db import get_conn
from backend.schemas import RatingIn, RatingOut
from backend.services.recommender import get_service

log = logging.getLogger(__name__)
router = APIRouter(prefix="/ratings", tags=["ratings"])


@router.post("", response_model=RatingOut, status_code=201)
def create_rating(body: RatingIn) -> RatingOut:
    now_ts = int(time.time())
    with get_conn() as conn:
        if conn.execute("SELECT 1 FROM users WHERE user_id = ?", (body.user_id,)).fetchone() is None:
            raise HTTPException(status_code=404, detail=f"Không tìm thấy user #{body.user_id}")
        if conn.execute("SELECT 1 FROM movies WHERE movie_id = ?", (body.movie_id,)).fetchone() is None:
            raise HTTPException(status_code=404, detail=f"Không tìm thấy phim #{body.movie_id}")

        conn.execute(
            """
            INSERT INTO ratings (user_id, movie_id, rating, timestamp)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(user_id, movie_id) DO UPDATE SET
                rating = excluded.rating,
                timestamp = excluded.timestamp
            """,
            (body.user_id, body.movie_id, body.rating, now_ts),
        )

    try:
        get_service().add_rating(body.user_id, body.movie_id, float(body.rating))
    except Exception:
        log.exception("Live retrain loi voi user=%s movie=%s", body.user_id, body.movie_id)

    return RatingOut(
        user_id=body.user_id,
        movie_id=body.movie_id,
        rating=body.rating,
        timestamp=now_ts,
    )
