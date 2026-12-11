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

## Nhánh Git
| Nhánh | Người phụ trách |
|---|---|
| `dev/tv1-ai` | TV1 – Trần Hữu Nam |
| `dev/tv2-evaluation` | TV2 – Phạm Viết Thắng |
| `dev/tv3-backend` | TV3 – Nguyễn Thanh Liêm |
| `dev/tv4-frontend` | TV4 – Nguyễn Quang Vinh |

Làm trên nhánh của mình, mở Pull Request vào `main`; không commit `.env`, `data/raw/`, `node_modules/`.
