"""FastAPI app.  Chạy (từ thư mục Code/):  uvicorn backend.main:app --reload --port 8000
Tài liệu API tự sinh: http://localhost:8000/docs.  Người phụ trách: TV3 (Nguyễn Thanh Liêm)."""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from ai_engine import config
from backend.database.db import init_db
from backend.routers import metrics, movies, ratings, recommendations, users
from backend.services.recommender import build_service

# TODO(TV3): lifespan (init_db, build_service), CORS cho http://localhost:5173, include_router,
#            /health, mount thư mục outputs/charts tại /charts
app = FastAPI(title="Movie Recommender (Đề tài 48)")
