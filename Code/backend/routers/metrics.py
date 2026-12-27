"""Router /models.  Người phụ trách: TV3 (Nguyễn Thanh Liêm)."""
import json

from fastapi import APIRouter, HTTPException

from ai_engine import config

router = APIRouter(prefix="/models", tags=["models"])


@router.get("/metrics")
def get_metrics() -> dict:
    if not config.METRICS_PATH.exists():
        raise HTTPException(
            status_code=404,
            detail="Chưa có dữ liệu so sánh mô hình. Chạy `python run_benchmark.py` trước.",
        )

    payload = json.loads(config.METRICS_PATH.read_text(encoding="utf-8"))
    meta = payload.get("meta") if isinstance(payload.get("meta"), dict) else {}
    raw_models = payload.get("models")

    # Frontend ModelComparison.jsx mong đợi models là list thay vì dict
    if isinstance(raw_models, dict):
        models_list = [
            {"model": key, **(val if isinstance(val, dict) else {})}
            for key, val in raw_models.items()
        ]
    elif isinstance(raw_models, list):
        models_list = raw_models
    else:
        models_list = []

    return {
        "dataset": payload.get("dataset") or meta.get("dataset", "MovieLens 100K"),
        "top_k": payload.get("top_k") or meta.get("top_k", config.TOP_K),
        "meta": meta,
        "models": models_list,
    }
