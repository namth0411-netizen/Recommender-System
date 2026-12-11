"""Router /models.  Người phụ trách: TV3 (Nguyễn Thanh Liêm)."""
import json

from fastapi import APIRouter, HTTPException

from ai_engine import config

router = APIRouter(prefix="/models", tags=["models"])

# TODO(TV3): GET "/metrics" -> đọc outputs/metrics_summary.json (404 nếu chưa chạy run_benchmark.py)
