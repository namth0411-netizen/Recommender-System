"""Test API backend (Câu 9 - Tuần 3). Người phụ trách: TV2 (Phạm Viết Thắng).

Chạy (từ thư mục Code/):
    pytest backend/tests/test_api.py -v
"""
from __future__ import annotations

import sqlite3
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from backend.database import db
from backend.main import app


def _init_empty_sqlite(db_path: Path) -> None:
    """Tạo database SQLite rỗng với đúng cấu trúc bảng tối thiểu để test."""
    conn = sqlite3.connect(db_path)
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT NOT NULL DEFAULT 'web',
            created_at INTEGER NOT NULL
        );
        CREATE TABLE IF NOT EXISTS movies (
            movie_id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            release_date TEXT,
            genres TEXT,
            poster_url TEXT
        );
        CREATE TABLE IF NOT EXISTS ratings (
            user_id INTEGER NOT NULL,
            movie_id INTEGER NOT NULL,
            rating INTEGER NOT NULL,
            timestamp INTEGER NOT NULL,
            PRIMARY KEY (user_id, movie_id)
        );
        """
    )
    conn.commit()
    conn.close()


@pytest.fixture()
def empty_db_client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """TestClient dùng SQLite tạm rỗng, không ảnh hưởng dữ liệu thật."""
    test_db = tmp_path / "empty_test.db"
    _init_empty_sqlite(test_db)

    def _get_test_conn():
        conn = sqlite3.connect(test_db)
        conn.row_factory = sqlite3.Row
        return conn

    # Thay kết nối DB trong module db và các router liên quan
    monkeypatch.setattr(db, "get_conn", _get_test_conn)
    for mod_name in (
        "backend.routers.users",
        "backend.routers.movies",
        "backend.routers.ratings",
    ):
        try:
            mod = __import__(mod_name, fromlist=["get_conn"])
            if hasattr(mod, "get_conn"):
                monkeypatch.setattr(mod, "get_conn", _get_test_conn)
        except Exception:
            pass

    return TestClient(app, raise_server_exceptions=False)


# ------------------------------------------------------------------ 1. Health & Database rỗng
def test_health(empty_db_client: TestClient) -> None:
    res = empty_db_client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


def test_empty_database_list_endpoints(empty_db_client: TestClient) -> None:
    res_users = empty_db_client.get("/users")
    assert res_users.status_code == 200
    assert res_users.json() == []

    res_movies = empty_db_client.get("/movies")
    assert res_movies.status_code == 200


# ------------------------------------------------------------------ 2. User / Movie không tồn tại
def test_user_not_found_returns_404_json(empty_db_client: TestClient) -> None:
    res = empty_db_client.get("/users/999999/ratings")
    assert res.status_code == 404
    body = res.json()
    assert "detail" in body and isinstance(body["detail"], str)


def test_movie_not_found_returns_404_json(empty_db_client: TestClient) -> None:
    res = empty_db_client.get("/movies/999999")
    assert res.status_code == 404
    body = res.json()
    assert "detail" in body and isinstance(body["detail"], str)


def test_user_exists_but_no_ratings_returns_empty_list(empty_db_client: TestClient) -> None:
    create_res = empty_db_client.post("/users")
    assert create_res.status_code == 201
    new_user_id = create_res.json()["user_id"]

    res = empty_db_client.get(f"/users/{new_user_id}/ratings")
    assert res.status_code == 200
    assert res.json() == []


# ------------------------------------------------------------------ 3. Rating ngoài miền & thiếu field
@pytest.mark.parametrize("bad_rating", [0, 6, -1, 10])
def test_rating_out_of_range_returns_422_json(empty_db_client: TestClient, bad_rating: int) -> None:
    res = empty_db_client.post(
        "/ratings",
        json={"user_id": 1, "movie_id": 1, "rating": bad_rating},
    )
    assert res.status_code == 422
    body = res.json()
    assert "detail" in body and isinstance(body["detail"], str)


@pytest.mark.parametrize(
    "payload",
    [
        {"user_id": 1, "movie_id": 1},   # thiếu rating
        {"user_id": 1, "rating": 4},     # thiếu movie_id
        {"movie_id": 1, "rating": 4},    # thiếu user_id
        {},                              # thiếu tất cả
    ],
)
def test_rating_missing_field_returns_422_json(empty_db_client: TestClient, payload: dict) -> None:
    res = empty_db_client.post("/ratings", json=payload)
    assert res.status_code == 422
    body = res.json()
    assert "detail" in body and isinstance(body["detail"], str)