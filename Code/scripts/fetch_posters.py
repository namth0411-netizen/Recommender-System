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

TMDB_SEARCH_URL = "https://api.themoviedb.org/3/search/movie"
TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/w500"
DATA_DIR = ROOT / "data"
POSTERS_DIR = ROOT / "frontend" / "public" / "posters"
OUTPUT_CSV = DATA_DIR / "movie_posters.csv"
UNMATCHED_CSV = DATA_DIR / "movie_posters_unmatched.csv"


def load_env() -> None:
    """Đọc TMDB_API_KEY từ file .env."""
    env_path = ROOT / ".env"
    if not env_path.exists():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


def parse_title(raw: str) -> tuple[str, int | None]:
    """'Usual Suspects, The (1995)' -> ('The Usual Suspects', 1995)."""
    text = raw.strip()
    year: int | None = None

    year_match = re.search(r"\((\d{4})\)\s*$", text)
    if year_match:
        year = int(year_match.group(1))
        text = text[: year_match.start()].strip()

    # Loại bỏ tên phụ trong ngoặc đơn nếu có ở cuối, ví dụ: "Movie (AKA Alt Title)"
    text = re.sub(r"\s*\([^)]*\)\s*$", "", text).strip()

    # Chuyển mạo từ ở cuối về đầu: "Usual Suspects, The" -> "The Usual Suspects"
    article_match = re.match(r"^(.*),\s*(The|A|An)$", text, flags=re.IGNORECASE)
    if article_match:
        text = f"{article_match.group(2)} {article_match.group(1)}".strip()

    return text, year


def search_movie(
    session: requests.Session,
    api_key: str,
    title: str,
    year: int | None,
) -> dict | None:
    """Gọi GET https://api.themoviedb.org/3/search/movie, ưu tiên kết quả có năm trùng; trả None nếu không khớp."""
    params: dict[str, str | int] = {
        "api_key": api_key,
        "query": title,
        "include_adult": "false",
    }
    if year is not None:
        params["year"] = year

    try:
        resp = session.get(TMDB_SEARCH_URL, params=params, timeout=15)
        resp.raise_for_status()
        results = resp.json().get("results") or []
    except requests.RequestException:
        return None

    # Nếu tìm kèm năm không ra kết quả thì thử lại không kèm năm
    if not results and year is not None:
        params.pop("year", None)
        try:
            resp = session.get(TMDB_SEARCH_URL, params=params, timeout=15)
            resp.raise_for_status()
            results = resp.json().get("results") or []
        except requests.RequestException:
            return None

    if not results:
        return None

    # Ưu tiên kết quả trùng năm phát hành
    if year is not None:
        year_str = str(year)
        exact_year = [r for r in results if str(r.get("release_date", "")).startswith(year_str)]
        if exact_year:
            return exact_year[0]

    return results[0]


def download_poster(session: requests.Session, poster_url: str, dest: Path) -> bool:
    """Tải ảnh poster về máy."""
    try:
        resp = session.get(poster_url, timeout=20)
        resp.raise_for_status()
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(resp.content)
        return True
    except requests.RequestException:
        return False


def main() -> None:
    parser = argparse.ArgumentParser(description="Lấy poster phim từ TMDB cho MovieLens 100K.")
    parser.add_argument("--download", action="store_true", help="Tải ảnh .jpg vào frontend/public/posters/")
    parser.add_argument("--limit", type=int, default=None, help="Giới hạn số phim chạy thử")
    parser.add_argument("--delay", type=float, default=0.1, help="Thời gian chờ (giây) giữa các request")
    args = parser.parse_args()

    load_env()
    api_key = os.getenv("TMDB_API_KEY", "").strip()
    if not api_key:
        print("Lỗi: Chưa tìm thấy TMDB_API_KEY trong biến môi trường hoặc file .env!", file=sys.stderr)
        sys.exit(1)

    _, movies = load_movielens()
    movies = movies.sort_values("item_id").reset_index(drop=True)
    if args.limit is not None and args.limit > 0:
        movies = movies.head(args.limit)

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    matched_rows: list[dict[str, str | int]] = []
    unmatched_rows: list[dict[str, str | int]] = []

    total = len(movies)
    session = requests.Session()

    for idx, row in enumerate(movies.itertuples(index=False), start=1):
        movie_id = int(row.item_id)
        raw_title = str(row.title)
        clean_title, year = parse_title(raw_title)

        hit = search_movie(session, api_key, clean_title, year)
        tmdb_id = ""
        poster_url = ""

        if hit and hit.get("poster_path"):
            tmdb_id = str(hit.get("id", ""))
            poster_url = f"{TMDB_IMAGE_BASE}{hit['poster_path']}"
            matched_rows.append(
                {
                    "movie_id": movie_id,
                    "title": raw_title,
                    "tmdb_id": tmdb_id,
                    "poster_url": poster_url,
                }
            )
            if args.download:
                download_poster(session, poster_url, POSTERS_DIR / f"{movie_id}.jpg")
        else:
            matched_rows.append(
                {
                    "movie_id": movie_id,
                    "title": raw_title,
                    "tmdb_id": str(hit.get("id", "")) if hit else "",
                    "poster_url": "",
                }
            )
            unmatched_rows.append(
                {
                    "movie_id": movie_id,
                    "title": raw_title,
                    "parsed_title": clean_title,
                    "year": year if year is not None else "",
                }
            )

        if idx % 25 == 0 or idx == total:
            print(f"[{idx}/{total}] Đã xử lý... (không khớp: {len(unmatched_rows)})")

        if args.delay > 0 and idx < total:
            time.sleep(args.delay)

    with OUTPUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["movie_id", "title", "tmdb_id", "poster_url"])
        writer.writeheader()
        writer.writerows(matched_rows)

    with UNMATCHED_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["movie_id", "title", "parsed_title", "year"])
        writer.writeheader()
        writer.writerows(unmatched_rows)

    ok_count = total - len(unmatched_rows)
    print(f"\nHoàn tất! Khớp poster: {ok_count}/{total} | Không khớp: {len(unmatched_rows)}")
    print(f"Đã lưu: {OUTPUT_CSV}")
    print(f"Đã lưu: {UNMATCHED_CSV}")


if __name__ == "__main__":
    main()