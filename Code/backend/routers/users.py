"""Router /users.  Người phụ trách: TV3 (Nguyễn Thanh Liêm)."""
import time

from fastapi import APIRouter, HTTPException, Query

from backend.database.db import get_conn, row_to_movie
from backend.schemas import Movie, UserOut, UserRatingOut

router = APIRouter(prefix="/users", tags=["users"])


@router.get("", response_model=list[UserOut])
def list_users(
    limit: int = Query(100, ge=1, le=2000),
    offset: int = Query(0, ge=0),
) -> list[UserOut]:
    with get_conn() as conn:
        rows = conn.execute(
            """
            SELECT u.user_id, u.source, COUNT(r.movie_id) AS n_ratings
            FROM users u
            LEFT JOIN ratings r ON r.user_id = u.user_id
            GROUP BY u.user_id, u.source
            ORDER BY CASE WHEN u.source = 'web' THEN 0 ELSE 1 END, u.user_id ASC
            LIMIT ? OFFSET ?
            """,
            (limit, offset),
        ).fetchall()
    return [
        UserOut(
            user_id=int(row["user_id"]),
            source=str(row["source"]),
            n_ratings=int(row["n_ratings"]),
        )
        for row in rows
    ]


@router.post("", response_model=UserOut, status_code=201)
def create_user() -> UserOut:
    with get_conn() as conn:
        cursor = conn.execute(
            "INSERT INTO users (source, created_at) VALUES ('web', ?)",
            (int(time.time()),),
        )
        new_id = int(cursor.lastrowid)
    return UserOut(user_id=new_id, source="web", n_ratings=0)


@router.get("/{user_id}/ratings", response_model=list[UserRatingOut])
def get_user_ratings(user_id: int) -> list[UserRatingOut]:
    with get_conn() as conn:
        if conn.execute("SELECT 1 FROM users WHERE user_id = ?", (user_id,)).fetchone() is None:
            raise HTTPException(status_code=404, detail=f"Không tìm thấy user #{user_id}")
        rows = conn.execute(
            """
            SELECT r.user_id, r.movie_id, r.rating, r.timestamp,
                   m.title, m.release_date, m.genres, m.poster_url
            FROM ratings r
            JOIN movies m ON m.movie_id = r.movie_id
            WHERE r.user_id = ?
            ORDER BY r.timestamp DESC, r.movie_id ASC
            """,
            (user_id,),
        ).fetchall()

    return [
        UserRatingOut(
            user_id=int(row["user_id"]),
            movie_id=int(row["movie_id"]),
            rating=int(row["rating"]),
            timestamp=int(row["timestamp"]),
            movie=Movie(**row_to_movie(row)),
        )
        for row in rows
    ]
