"""Lấy poster phim từ TMDB cho MovieLens 100K (tìm theo tên phim + năm).  Người phụ trách: TV2 (Phạm Viết Thắng).

Chuẩn bị: xin API key v3 (miễn phí) tại themoviedb.org, đặt vào .env:  TMDB_API_KEY=...
Chạy:     python scripts/fetch_posters.py [--download] [--limit N]
Kết quả:  data/movie_posters.csv (movie_id, title, tmdb_id, poster_url)
          data/movie_posters_unmatched.csv (phim không khớp -> web dùng ô gradient)
Ảnh poster: https://image.tmdb.org/t/p/w500 + poster_path.  --download: tải ảnh vào frontend/public/posters/{movie_id}.jpg
Website phải ghi nguồn: "This product uses the TMDB API but is not endorsed or certified by TMDB."
"""
import argparse
import csv
import os
import re
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ai_engine.data_loader import load_movielens  # noqa: E402


def load_env() -> None:
    """Đọc TMDB_API_KEY từ file .env."""
    # TODO(TV2)
    raise NotImplementedError


def parse_title(raw: str) -> tuple[str, int | None]:
    """'Usual Suspects, The (1995)' -> ('The Usual Suspects', 1995)."""
    # TODO(TV2)
    raise NotImplementedError


def search_movie(session: requests.Session, api_key: str, title: str, year: int | None):
    """Gọi GET https://api.themoviedb.org/3/search/movie, ưu tiên kết quả có năm trùng; trả None nếu không khớp."""
    # TODO(TV2)
    raise NotImplementedError


def main() -> None:
    # TODO(TV2)
    raise NotImplementedError


if __name__ == "__main__":
    main()
