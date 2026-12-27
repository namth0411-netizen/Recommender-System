# Code – Hệ thống gợi ý phim (Đề tài 48)

Thư mục `Code/` của repo AI48_Recommender (các thư mục `DOCX/`, `PPTX/`, `Extra/` nằm ở cấp ngoài). Các file ở đây mới chỉ là **khung**
(import, chữ ký hàm, `TODO(TVx)`); mỗi người tự code phần của mình, xem `docs/TASKS.md`.

```
Code/
├── ai_engine/            # AI (TV1, TV2): data_loader, base, user_knn, svd_model, popularity, content_based, evaluation, recommender_service
├── run_benchmark.py      # so sánh mô hình (TV2)
├── scripts/fetch_posters.py  # poster TMDB (TV2)
├── backend/              # FastAPI + SQLite (TV3); backend/tests/ do TV2 viết
├── frontend/             # React + Vite (TV4)
├── data/                 # dữ liệu (xem data/README.md)
├── outputs/              # kết quả thực nghiệm
└── docs/                 # API_CONTRACT.md, TASKS.md
```

## Cài đặt (chạy các lệnh trong thư mục `Code/`)
```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                   # điền TMDB_API_KEY (không commit .env)
# tải MovieLens 100K vào data/raw/ml-100k/ (xem data/README.md)

python run_benchmark.py                                 # TV2
uvicorn backend.main:app --reload --port 8000           # TV3
cd frontend && npm install && npm run dev               # TV4
pytest backend/tests -q                                 # TV2
```

## Ví dụ: User-based CF (TV1, tuần 2)

Chạy trong `Code/` sau khi đặt `u.data`, `u.item` vào `data/raw/ml-100k/`:

```python
from ai_engine.data_loader import load_movielens, preprocess_ratings
from ai_engine.user_knn import train_cf, recommend_for_user

ratings, movies = load_movielens()
ratings = preprocess_ratings(ratings)            # bỏ trùng/lỗi, loại phim dưới 5 rating: 100000 -> 99287 rating
item_ids = sorted(int(i) for i in movies.item_id)
model = train_cf(ratings, item_ids)              # cosine, k = config.K_NEIGHBORS

recommend_for_user(model, user_id=1, top_k=10)   # [(item_id, điểm dự đoán 1–5), ...] không chứa phim user 1 đã chấm
model.update_user(user_id=1, item_id=50, rating=5)   # Live Retrain: gợi ý tính lại ngay từ rating mới
```

Kiểm tra mọi mô hình có đúng giao diện chung (`ai_engine/base.py`): `pytest tests -q` (mô hình chưa cài sẽ báo lỗi, đó là bình thường).

## Backend FastAPI & SVD (TV3)

Chạy trong thư mục `Code/` sau khi đặt MovieLens 100K vào `data/raw/ml-100k/`:

```powershell
uvicorn backend.main:app --reload --port 8000
```

- Lần đầu chạy, backend tự tạo `data/app.db` và nạp `u.data`, `u.item` (kèm `data/movie_posters.csv` nếu có). Có thể đổi đường dẫn qua biến môi trường `APP_DB_PATH` và `ML100K_DIR`.
- Swagger UI: `http://localhost:8000/docs`. CORS đã mở cho frontend ở cổng `5173`.
- Chạy lại bước chọn số nhân tố ẩn `f` cho SVD (đang chốt `SVD_FACTORS = 10` trong `ai_engine/config.py`):

```powershell
$env:OMP_NUM_THREADS="1"; $env:OPENBLAS_NUM_THREADS="1"
python -m ai_engine.svd_model
```

Sơ đồ CSDL và luồng Live Retrain: [`docs/BACKEND.md`](docs/BACKEND.md).

## Nhánh Git
| Nhánh | Người phụ trách |
|---|---|
| `dev/tv1-ai` | TV1 – Trần Hữu Nam |
| `dev/tv2-evaluation` | TV2 – Phạm Viết Thắng |
| `dev/tv3-backend` | TV3 – Nguyễn Thanh Liêm |
| `dev/tv4-frontend` | TV4 – Nguyễn Quang Vinh |

Làm trên nhánh của mình, mở Pull Request vào `main`; không commit `.env`, `data/raw/`, `node_modules/`.
