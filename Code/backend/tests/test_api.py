"""Kiểm thử API.  Người phụ trách: TV2 (Phạm Viết Thắng) — viết theo bảng kiểm thử trong báo cáo (mục 2.7).

Cần dữ liệu MovieLens 100K trong data/raw/ml-100k/.  Chạy:  pytest backend/tests -q
"""
import pytest
from fastapi.testclient import TestClient

# TODO(TV2): fixture client dùng database tạm (đặt biến môi trường APP_DB_PATH)


@pytest.mark.skip(reason="TODO(TV2)")
def test_health():
    pass


@pytest.mark.skip(reason="TODO(TV2): API-02 phim không tồn tại -> 404")
def test_movie_not_found():
    pass


@pytest.mark.skip(reason="TODO(TV2): API-01 user không tồn tại -> 404")
def test_user_not_found():
    pass


@pytest.mark.skip(reason="TODO(TV2): API-03 rating ngoài 1–5 -> 422")
def test_rating_out_of_range():
    pass


@pytest.mark.skip(reason="TODO(TV2): API-04 thiếu trường bắt buộc -> 422")
def test_rating_missing_field():
    pass


@pytest.mark.skip(reason="TODO(TV2): AI-01 Top 10, không có phim user đã đánh giá")
def test_recommendations_exclude_seen():
    pass


@pytest.mark.skip(reason="TODO(TV2): E2E-02 user mới chấm 5 phim rồi xem gợi ý đổi (Live Retrain)")
def test_new_user_live_retrain():
    pass
