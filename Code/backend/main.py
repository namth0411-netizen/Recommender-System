"""FastAPI app.  Chạy (từ thư mục Code/):  uvicorn backend.main:app --reload --port 8000
Tài liệu API tự sinh: http://localhost:8000/docs.  Người phụ trách: TV3 (Nguyễn Thanh Liêm)."""
from contextlib import asynccontextmanager
import sqlite3

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from ai_engine import config
from backend.database.db import init_db
from backend.routers import metrics, movies, ratings, recommendations, users
from backend.services.recommender import build_service


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    build_service()
    yield


app = FastAPI(title="Movie Recommender (Đề tài 48)", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(movies.router)
app.include_router(users.router)
app.include_router(ratings.router)
app.include_router(recommendations.router)
app.include_router(metrics.router)


@app.get("/health", tags=["health"])
def health() -> dict:
    return {"status": "ok"}


config.CHART_DIR.mkdir(parents=True, exist_ok=True)
app.mount("/charts", StaticFiles(directory=str(config.CHART_DIR)), name="charts")


@app.exception_handler(RequestValidationError)
async def validation_error_handler(request, exc: RequestValidationError):
    error = exc.errors()[0]
    field = ".".join(str(loc) for loc in error.get("loc", []))
    msg = error.get("msg", "Dữ liệu không hợp lệ")
    return JSONResponse({"detail": f"{field}: {msg}" if field else msg}, status_code=422)


@app.exception_handler(sqlite3.OperationalError)
async def db_error_handler(request, exc: sqlite3.OperationalError):
    return JSONResponse({"detail": "Cơ sở dữ liệu tạm thời không khả dụng"}, status_code=503)


@app.exception_handler(Exception)
async def internal_error_handler(request, exc: Exception):
    return JSONResponse({"detail": "Lỗi hệ thống nội bộ"}, status_code=500)
