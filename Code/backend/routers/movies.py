"""Router /movies.  Người phụ trách: TV3 (Nguyễn Thanh Liêm)."""
from fastapi import APIRouter, HTTPException, Query

from backend.database.db import get_conn, row_to_movie
from backend.schemas import Movie, MovieList

router = APIRouter(prefix="/movies", tags=["movies"])


@router.get("", response_model=MovieList)
def list_movies(
    page: int = Query(1, ge=1),
    page_size: int = Query(24, ge=1, le=100),
    search: str = Query(""),
    genre: str = Query(""),
) -> MovieList:
    conditions: list[str] = []
    params: list[object] = []

    if search.strip():
        conditions.append("INSTR(lower(title), lower(?)) > 0")
        params.append(search.strip())

    if genre.strip():
        conditions.append(
            "EXISTS (SELECT 1 FROM json_each(movies.genres) WHERE lower(json_each.value) = lower(?))"
        )
        params.append(genre.strip())

    where_sql = f" WHERE {' AND '.join(conditions)}" if conditions else ""
    offset = (page - 1) * page_size

    with get_conn() as conn:
        total = int(conn.execute(f"SELECT COUNT(*) FROM movies{where_sql}", params).fetchone()[0])
        rows = conn.execute(
            f"""
            SELECT movie_id, title, release_date, genres, poster_url
            FROM movies{where_sql}
            ORDER BY movie_id ASC
            LIMIT ? OFFSET ?
            """,
            [*params, page_size, offset],
        ).fetchall()

    return MovieList(
        items=[Movie(**row_to_movie(row)) for row in rows],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.get("/{movie_id}", response_model=Movie)
def get_movie(movie_id: int) -> Movie:
    with get_conn() as conn:
        row = conn.execute(
            "SELECT movie_id, title, release_date, genres, poster_url FROM movies WHERE movie_id = ?",
            (movie_id,),
        ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail=f"Không tìm thấy phim #{movie_id}")
    return Movie(**row_to_movie(row))
