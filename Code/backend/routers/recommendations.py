"""Router /recommendations.  Người phụ trách: TV3 (Nguyễn Thanh Liêm)."""
from fastapi import APIRouter, HTTPException, Query

from backend.database.db import get_conn, row_to_movie
from backend.schemas import ModelName, RecommendationOut, RecommendedMovie
from backend.services.recommender import get_service

router = APIRouter(prefix="/recommendations", tags=["recommendations"])


@router.get("/{user_id}", response_model=RecommendationOut)
def get_recommendations(
    user_id: int,
    model: ModelName = Query("cf"),
    top_k: int = Query(10, ge=1, le=100),
) -> RecommendationOut:
    with get_conn() as conn:
        if conn.execute("SELECT 1 FROM users WHERE user_id = ?", (user_id,)).fetchone() is None:
            raise HTTPException(status_code=404, detail=f"Không tìm thấy user #{user_id}")
        movie_count = int(conn.execute("SELECT COUNT(*) FROM movies").fetchone()[0])
        seen_ids = {
            int(row["movie_id"])
            for row in conn.execute("SELECT movie_id FROM ratings WHERE user_id = ?", (user_id,)).fetchall()
        }

    if movie_count == 0:
        return RecommendationOut(
            user_id=user_id,
            model="popularity",
            requested_model=model,
            fallback=(model != "popularity"),
            items=[],
        )

    svc = get_service()
    available = svc.available_models()
    if not available:
        raise HTTPException(status_code=503, detail="Chưa có mô hình gợi ý khả dụng.")

    # Dự phòng bằng popularity nếu mô hình được chọn chưa có trong service
    if model not in available:
        fallback_model: ModelName = "popularity" if "popularity" in available else available[0]
        rec_result = svc.recommend(user_id=user_id, model=fallback_model, top_k=top_k + len(seen_ids))
        used_model = rec_result["model"]
        fallback = True
    else:
        rec_result = svc.recommend(user_id=user_id, model=model, top_k=top_k + len(seen_ids))
        used_model = rec_result["model"]
        fallback = bool(rec_result["fallback"])

    items: list[RecommendedMovie] = []
    with get_conn() as conn:
        for item_id, score in rec_result["items"]:
            mid = int(item_id)
            if mid in seen_ids:
                continue
            row = conn.execute(
                "SELECT movie_id, title, release_date, genres, poster_url FROM movies WHERE movie_id = ?",
                (mid,),
            ).fetchone()
            if row is not None:
                items.append(RecommendedMovie(**row_to_movie(row), score=round(float(score), 4)))
                seen_ids.add(mid)
            if len(items) >= top_k:
                break

    return RecommendationOut(
        user_id=user_id,
        model=used_model,
        requested_model=model,
        fallback=fallback,
        items=items,
    )
