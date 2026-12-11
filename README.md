# AI48 Recommender – Hệ thống gợi ý phim

Đồ án môn **Trí tuệ nhân tạo** – Trường Đại học Giao thông vận tải TP.HCM · Giảng viên hướng dẫn: **Bùi Trọng Hiếu** · Đề tài 48.

## 📑 Mục lục

1. [Tổng quan dự án](#1-tổng-quan-dự-án)
2. [Mục tiêu](#2-mục-tiêu)
3. [Tính năng chính](#3-tính-năng-chính)
4. [Kiến trúc hệ thống](#4-kiến-trúc-hệ-thống)
5. [Luồng hoạt động](#5-luồng-hoạt-động)
6. [Công nghệ sử dụng](#6-công-nghệ-sử-dụng)
7. [Cấu trúc thư mục](#7-cấu-trúc-thư-mục)
8. [Dataset và xử lý dữ liệu](#8-dataset-và-xử-lý-dữ-liệu)
9. [Các thuật toán gợi ý](#9-các-thuật-toán-gợi-ý)
10. [Thiết kế cơ sở dữ liệu](#10-thiết-kế-cơ-sở-dữ-liệu)
11. [API Documentation](#11-api-documentation)
12. [Cài đặt môi trường](#12-cài-đặt-môi-trường)
13. [Cấu hình](#13-cấu-hình)
14. [Hướng dẫn chạy dự án](#14-hướng-dẫn-chạy-dự-án)
15. [Kiểm thử](#15-kiểm-thử)
16. [Đánh giá mô hình](#16-đánh-giá-mô-hình)
17. [Giao diện hệ thống](#17-giao-diện-hệ-thống)
18. [Hạn chế](#18-hạn-chế)
19. [Hướng phát triển](#19-hướng-phát-triển)
20. [Thành viên thực hiện](#20-thành-viên-thực-hiện)
21. [Tài liệu tham khảo](#21-tài-liệu-tham-khảo)

---

## 1. Tổng quan dự án

Hệ thống gợi ý phim (Recommender System) xây dựng trên bộ dữ liệu **MovieLens 100K** (943 người dùng, 1.682 phim, 100.000 đánh giá).
Nhóm cài đặt **4 mô hình gợi ý**, so sánh chúng trên cùng một tập train/test và đưa vào một website demo cho phép người dùng
khám phá phim, chấm sao và nhận danh sách Top 10 phim gợi ý.

## 2. Mục tiêu

- Cài đặt **Collaborative Filtering** (user-based) và **SVD (Matrix Factorization)**, một mô hình thực sự học từ dữ liệu.
- Cài đặt hai phương pháp đối chứng: **Popularity-based** và **Content-Based** (theo thể loại).
- So sánh 4 mô hình công bằng: cùng train/test, cùng K, cùng ngưỡng; chỉ số chính **Precision@10**, bổ sung **RMSE**.
- Đóng gói thành website chạy được (React + FastAPI) kèm **Live Retrain**: chấm sao xong, trang gợi ý thay đổi ngay.
- Phạm vi: website gợi ý phim, không phát video.

## 3. Tính năng chính

- Khám phá phim: lưới phim có poster, tìm theo tên, lọc theo thể loại, phân trang.
- Chấm sao 1–5 cho từng phim; xem lịch sử đánh giá.
- Nhận Top 10 gợi ý, chọn một trong 4 mô hình.
- Tạo user mới bằng nút **“+ User mới”**; user chưa có đánh giá được dự phòng bằng Popularity (cold-start).
- **Live Retrain:** rating mới được đưa vào mô hình ngay, không cần chạy lại huấn luyện thủ công.
- Trang so sánh mô hình: bảng Precision@10, RMSE và biểu đồ.
- Poster phim thật từ TMDB; phim thiếu poster hiển thị ô màu chuyển sắc (gradient).

## 4. Kiến trúc hệ thống

```mermaid
flowchart TD
    U[Người dùng - trình duyệt] --> FE[Frontend: React + Vite]
    FE -- HTTP + JSON --> BE[Backend: FastAPI]
    BE -- SQL --> DB[(SQLite: users, movies, ratings)]
    BE -- gọi hàm Python --> AI[ai_engine: 4 mô hình + Live Retrain]
    ML[MovieLens 100K] -- nạp lúc khởi tạo --> DB
    TM[TMDB API] -- poster, chạy 1 lần --> DB
```

| Lớp | Vai trò | Thư mục |
|---|---|---|
| Frontend | Giao diện, gọi API | `Code/frontend/` |
| Backend | API, kiểm tra dữ liệu, lưu rating, gọi AI | `Code/backend/` |
| AI engine | 4 mô hình, đánh giá, Live Retrain | `Code/ai_engine/` |
| Dữ liệu | MovieLens 100K, poster TMDB | `Code/data/` |

## 5. Luồng hoạt động

```mermaid
sequenceDiagram
    participant U as Người dùng
    participant F as Frontend
    participant B as Backend
    participant D as SQLite
    participant A as ai_engine
    U->>F: Chấm 5 sao cho một phim
    F->>B: POST /ratings
    B->>D: Lưu rating
    B->>A: add_rating() (Live Retrain)
    U->>F: Mở trang Gợi ý
    F->>B: GET /recommendations/{user_id}?model=cf
    B->>A: recommend()
    A-->>B: Top 10 (hoặc Popularity nếu user chưa có rating)
    B-->>F: JSON danh sách phim
    F-->>U: Hiển thị Top 10
```

## 6. Công nghệ sử dụng

| Nhóm | Công nghệ |
|---|---|
| Ngôn ngữ | Python 3, JavaScript |
| AI / dữ liệu | NumPy, pandas, SciPy, Matplotlib |
| Backend | FastAPI, Uvicorn, Pydantic, SQLite |
| Frontend | React 18, React Router, Vite |
| Kiểm thử | pytest, httpx |
| Nguồn ngoài | MovieLens 100K, TMDB API (poster) |

## 7. Cấu trúc thư mục

```
AI48_Recommender/
├── Code/
│   ├── ai_engine/               # AI: config, data_loader, base, user_knn, svd_model, popularity,
│   │                            #     content_based, evaluation, recommender_service
│   ├── backend/                 # main.py, schemas.py, database/, routers/, services/, tests/
│   ├── frontend/                # React + Vite: pages/, components/, services/api.js
│   ├── scripts/fetch_posters.py # lấy poster từ TMDB
│   ├── run_benchmark.py         # so sánh mô hình -> outputs/
│   ├── data/                    # dữ liệu (xem Code/data/README.md)
│   ├── outputs/                 # metrics_summary.json, charts/model_comparison.png
│   └── docs/                    # API_CONTRACT.md, TASKS.md
├── DOCX/                        # Báo cáo Word, tài liệu kế hoạch
├── PPTX/                        # Slide thuyết trình
├── Extra/anh_giao_dien/         # Ảnh chụp giao diện
├── .gitignore
└── README.md
```

## 8. Dataset và xử lý dữ liệu

**MovieLens 100K** (GroupLens Research): <https://grouplens.org/datasets/movielens/100k/>. Giải nén vào `Code/data/raw/ml-100k/`.

| File | Nội dung |
|---|---|
| `u.data` | 100.000 rating: `user_id, item_id, rating, timestamp` (tab) |
| `u.item` | 1.682 phim: mã, tên, ngày phát hành, 19 cờ thể loại (phân tách bằng `\|`, latin-1) |

Thống kê theo mô tả bộ dữ liệu: 943 người dùng · 1.682 phim · 100.000 rating · điểm nguyên 1–5 · độ thưa khoảng 93,7% · mỗi người dùng có ít nhất 20 rating.

Các bước xử lý: đọc dữ liệu → bỏ bản ghi trùng/lỗi → (tùy chọn) lọc phim quá ít rating → tạo ma trận User–Item →
chia train/test **80/20 theo từng user, seed 42**, dùng chung cho mọi mô hình.

## 9. Các thuật toán gợi ý

| Mô hình | Khóa API | Ý tưởng |
|---|---|---|
| User-based CF | `cf` | Tìm k người dùng giống nhất (cosine), dự đoán điểm từ rating của họ |
| SVD | `svd` | Trừ trung bình từng user, phân rã ma trận, giữ f nhân tố ẩn |
| Content-Based | `content` | Hồ sơ thể loại từ các phim user chấm ≥ 4, so cosine với thể loại từng phim |
| Popularity-based | `popularity` | Điểm trung bình có trọng số theo số lượt rating |

**User-based CF**

```
sim(u, v) = Σ r_ui · r_vi / ( √Σ r_ui² · √Σ r_vi² )
r̂_ui = r̄_u + Σ_{v∈N(u)} sim(u,v) · (r_vi − r̄_v) / Σ |sim(u,v)|
```

**SVD:** `R_c ≈ U Σ Vᵀ` (giữ f giá trị kỳ dị lớn nhất), `r̂_u = r̄_u + (r_c,u · V) Vᵀ`. Cách tính theo vector của user giúp cập nhật nhanh khi có rating mới.

**Popularity:** `score_i = v/(v+m) · R_i + m/(v+m) · C` (v: số rating của phim, R_i: rating trung bình, C: trung bình toàn tập, m: ngưỡng).

**Cold-start:** user chưa có rating được gợi ý bằng Popularity (`fallback = true` trong phản hồi API).

## 10. Thiết kế cơ sở dữ liệu

SQLite (`Code/data/app.db`, tự tạo khi chạy backend lần đầu).

| Bảng | Cột chính |
|---|---|
| `users` | `user_id` (PK), `source` (`movielens` hoặc `web`), `created_at` |
| `movies` | `movie_id` (PK), `title`, `release_date`, `genres`, `poster_url` |
| `ratings` | `user_id` (FK), `movie_id` (FK), `rating` (1–5), `timestamp`; khóa chính (`user_id`, `movie_id`) |

## 11. API Documentation

Tài liệu tự sinh: `http://localhost:8000/docs`. Chi tiết trong [`Code/docs/API_CONTRACT.md`](Code/docs/API_CONTRACT.md). Lỗi trả JSON `{"detail": "..."}` (404 không tìm thấy, 422 dữ liệu không hợp lệ).

| Method | Endpoint | Mô tả |
|---|---|---|
| GET | `/health` | Kiểm tra server |
| GET | `/movies` | Danh sách phim (`page`, `page_size`, `search`, `genre`) |
| GET | `/movies/{movie_id}` | Chi tiết phim |
| GET | `/users` | Danh sách user |
| POST | `/users` | Tạo user mới |
| GET | `/users/{user_id}/ratings` | Lịch sử đánh giá |
| POST | `/ratings` | Gửi rating 1–5 (và cập nhật mô hình ngay) |
| GET | `/recommendations/{user_id}` | Top K gợi ý (`model` = `cf`, `svd`, `popularity`, `content`) |
| GET | `/models/metrics` | Kết quả so sánh mô hình |

## 12. Cài đặt môi trường

Yêu cầu: Python 3.10+, Node.js 18+, Git. Chạy các lệnh trong thư mục `Code/`.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cd frontend && npm install && cd ..
```

Tải MovieLens 100K vào `data/raw/ml-100k/` (xem `Code/data/README.md`).

## 13. Cấu hình

Sao chép `.env.example` thành `.env` (không commit file này).

| Biến | Ý nghĩa |
|---|---|
| `TMDB_API_KEY` | API key v3 của TMDB (miễn phí) để lấy poster |
| `ML100K_DIR` | (tùy chọn) thư mục MovieLens, mặc định `data/raw/ml-100k` |
| `APP_DB_PATH` | (tùy chọn) đường dẫn file SQLite, mặc định `data/app.db` |
| `VITE_API_URL` | (frontend) địa chỉ backend, mặc định `http://localhost:8000` |

Thông số mô hình và đánh giá nằm trong `Code/ai_engine/config.py` (K = 10, ngưỡng rating ≥ 4, seed 42, số láng giềng k, số nhân tố ẩn f...).

## 14. Hướng dẫn chạy dự án

```bash
# 1. So sánh các mô hình -> outputs/metrics_summary.json, outputs/charts/model_comparison.png
python run_benchmark.py

# 2. (Tùy chọn) lấy poster; thêm --download để tải ảnh về chạy offline khi bảo vệ
python scripts/fetch_posters.py --download

# 3. Backend: http://localhost:8000/docs
uvicorn backend.main:app --reload --port 8000

# 4. Frontend: http://localhost:5173
cd frontend && npm run dev
```

## 15. Kiểm thử

```bash
pytest backend/tests -q
```

Các nhóm kiểm thử: dữ liệu biên của API (user/phim không tồn tại, rating ngoài 1–5, thiếu trường, database rỗng), gợi ý không chứa phim đã đánh giá,
luồng user mới chấm sao rồi xem gợi ý thay đổi (Live Retrain), và trạng thái giao diện (loading, lỗi, rỗng). Bảng kiểm thử đầy đủ nằm trong báo cáo (mục 2.7).

## 16. Đánh giá mô hình

Thiết lập: MovieLens 100K · chia 80/20 theo từng user · seed 42 · K = 10 · phim phù hợp = rating ≥ 4 trong tập test.

| Mô hình | Precision@10 | RMSE |
|---|---|---|
| Popularity-based | _chưa có_ | _chưa có_ |
| User-based CF | _chưa có_ | _chưa có_ |
| SVD | _chưa có_ | _chưa có_ |
| Content-Based | _chưa có_ | không áp dụng |

> Điền số liệu sau khi chạy `python run_benchmark.py` trên dữ liệu thật. Content-Based không dự đoán rating trên thang 1–5 nên không có RMSE.
> Popularity dự đoán điểm bằng rating trung bình của từng phim.

## 17. Giao diện hệ thống

Ảnh chụp lưu trong [`Extra/anh_giao_dien/`](Extra/anh_giao_dien/).

| Trang | Chức năng |
|---|---|
| Trang chủ | Phim nổi bật |
| Khám phá | Lưới phim, tìm kiếm, lọc thể loại |
| Chi tiết phim | Thông tin phim, chấm sao |
| Gợi ý cho tôi | Top 10, chọn mô hình, nút “+ User mới” |
| So sánh mô hình | Bảng metric và biểu đồ |
| About | Giới thiệu, ghi nguồn dữ liệu và TMDB |

## 18. Hạn chế

- Cold-start: user mới hoặc ít đánh giá chưa được gợi ý cá nhân hóa tốt (hiện dự phòng bằng Popularity).
- MovieLens 100K có quy mô nhỏ và độ thưa cao; đánh giá mới ở mức offline.
- User-based CF tính độ tương đồng với toàn bộ người dùng nên chậm hơn khi dữ liệu lớn.
- Poster phụ thuộc TMDB nên một số phim có thể thiếu ảnh (dùng ô gradient thay thế).
- Chưa phát video phim và chưa thử nghiệm với người dùng thật.

## 19. Hướng phát triển

- Thử Hybrid (kết hợp Content-Based và CF) hoặc các biến thể Matrix Factorization khác (ví dụ ALS).
- Cải thiện cold-start bằng thông tin thể loại và hồ sơ người dùng.
- Tối ưu tốc độ khi dữ liệu lớn (lưu sẵn ma trận tương đồng, cache kết quả).
- Bổ sung đăng nhập và thu thập phản hồi để đánh giá online.

## 20. Thành viên thực hiện

| Thành viên | MSSV | Phụ trách | Nhánh |
|---|---|---|---|
| Trần Hữu Nam | _điền_ | Tiền xử lý, User-based CF, SVD, Live Retrain | `dev/tv1-ai` |
| Phạm Viết Thắng | _điền_ | Popularity, Content-Based, đánh giá, kiểm thử API, poster TMDB | `dev/tv2-evaluation` |
| Nguyễn Thanh Liêm | _điền_ | Backend FastAPI, cơ sở dữ liệu, API | `dev/tv3-backend` |
| Nguyễn Quang Vinh | _điền_ | Frontend React, kiểm thử end-to-end | `dev/tv4-frontend` |

Quy ước: mỗi người làm trên nhánh của mình, mở Pull Request vào `main`; không commit `.env`, `Code/data/raw/`, `node_modules/`.
Việc chi tiết từng người: [`Code/docs/TASKS.md`](Code/docs/TASKS.md).

## 21. Tài liệu tham khảo

1. Stuart Russell, Peter Norvig. *Artificial Intelligence: A Modern Approach*, 4th Edition. Pearson, 2021.
2. F. Maxwell Harper, Joseph A. Konstan. *The MovieLens Datasets: History and Context*. ACM TiiS 5(4), 2015.
3. Francesco Ricci, Lior Rokach, Bracha Shapira (eds.). *Recommender Systems Handbook*, 2nd Edition. Springer, 2015.
4. Badrul Sarwar et al. *Item-based Collaborative Filtering Recommendation Algorithms*. WWW, 2001.
5. GroupLens Research. MovieLens datasets: <https://grouplens.org/datasets/movielens/>
6. FastAPI: <https://fastapi.tiangolo.com/> · React: <https://react.dev/> · TMDB API: <https://developer.themoviedb.org/docs>

---

Dữ liệu: MovieLens (GroupLens Research). This product uses the TMDB API but is not endorsed or certified by TMDB.
