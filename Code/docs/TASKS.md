# Việc cần làm theo thành viên (khớp file Excel kế hoạch)

Mọi file mới chỉ có khung (import + chữ ký hàm + `TODO(TVx)`), người phụ trách tự cài đặt.

## TV1 – Trần Hữu Nam · AI: CF & SVD · nhánh `dev/tv1-ai`
`ai_engine/data_loader.py`, `base.py`, `user_knn.py`, `svd_model.py`, `recommender_service.py`, `config.py`
- [ ] Đọc u.data/u.item, `inspect_dataset`, tiền xử lý, ma trận User–Item
- [ ] CF (cosine, k láng giềng), SVD (f nhân tố ẩn), thử tham số rồi ghi vào `ThongSo_Chot`
- [ ] Live Retrain (`update_user`), cold-start, `RecommenderService`

## TV2 – Phạm Viết Thắng · Popularity, Content-Based, đánh giá, test API, poster · nhánh `dev/tv2-evaluation`
`ai_engine/popularity.py`, `content_based.py`, `evaluation.py`, `run_benchmark.py`, `scripts/fetch_posters.py`, `backend/tests/`
- [ ] Popularity, Content-Based, chia train/test chung cùng TV1
- [ ] Precision@10, RMSE, `run_benchmark.py` → `outputs/metrics_summary.json` + `outputs/charts/model_comparison.png`
- [ ] Xin TMDB API key, `fetch_posters.py` (tùy chọn `--download` để chạy offline khi bảo vệ)
- [ ] Test API theo bảng kiểm thử mục 2.7, báo lỗi cho TV3; README phần chạy test

## TV3 – Nguyễn Thanh Liêm · Backend & Database · nhánh `dev/tv3-backend`
`backend/` (`main.py`, `routers/`, `database/db.py`, `schemas.py`, `services/recommender.py`)
- [ ] SQLite + 8 endpoint theo `API_CONTRACT.md`, gọi Live Retrain sau `POST /ratings`
- [ ] Validation, xử lý lỗi, sơ đồ kiến trúc + ERD, README phần chạy backend

## TV4 – Nguyễn Quang Vinh · Frontend & E2E · nhánh `dev/tv4-frontend`
`frontend/src/`
- [ ] 6 trang, `MovieCard` (poster + gradient dự phòng), `StarRating`, nút “+ User mới”
- [ ] Trạng thái loading/error/empty, kiểm thử E2E, chụp ảnh vào `Extra/anh_giao_dien/`
