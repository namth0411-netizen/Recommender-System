# Kiến trúc Backend & CSDL (TV3)

Người phụ trách: Nguyễn Thanh Liêm (TV3).

## 1. Sơ đồ CSDL (SQLite: `data/app.db`)

```mermaid
erDiagram
    USERS ||--o{ RATINGS : rates
    MOVIES ||--o{ RATINGS : receives
    USERS {
        int user_id PK
        string source
        int created_at
    }
    MOVIES {
        int movie_id PK
        string title
        string release_date
        string genres
        string poster_url
    }
    RATINGS {
        int user_id PK,FK
        int movie_id PK,FK
        int rating
        int timestamp
    }
```

- Lần đầu khởi động server, `init_db()` tự tạo bảng và nạp MovieLens 100K (`data/raw/ml-100k/`) gồm 943 user, 1.682 phim, 100.000 rating.
- Nếu có `data/movie_posters.csv` (hoặc ảnh tải sẵn trong `frontend/public/posters/{movie_id}.jpg`), cột `poster_url` sẽ được nạp tương ứng.
- `GET /users` sắp xếp user `source='web'` lên trước để user mới tạo luôn dễ chọn trên giao diện.

## 2. Luồng xử lý và Live Retrain

```mermaid
sequenceDiagram
    participant FE as React (TV4)
    participant BE as FastAPI (TV3)
    participant DB as SQLite
    participant AI as RecommenderService
    FE->>BE: POST /ratings {user_id, movie_id, rating}
    BE->>DB: Kiểm tra user, phim và lưu (upsert)
    BE->>AI: add_rating(user_id, movie_id, rating)
    BE-->>FE: 201 {user_id, movie_id, rating, timestamp}
    FE->>BE: GET /recommendations/{user_id}?model=svd&top_k=10
    BE->>AI: recommend(user_id, model, top_k)
    AI-->>BE: Top K (hoặc Popularity nếu chưa có rating)
    BE-->>FE: 200 {user_id, model, requested_model, fallback, items}
```

## 3. Kiểm tra đầu vào & mã lỗi

Lỗi trả về dạng `{"detail": "..."}`:
- `422`: thiếu trường, thừa trường hoặc `rating` không phải số nguyên từ 1 đến 5.
- `404`: không tìm thấy user, phim hoặc file `outputs/metrics_summary.json`.
- `503`: lỗi kết nối SQLite hoặc chưa có mô hình gợi ý khả dụng.
- `500`: lỗi nội bộ.

## 4. Chọn số nhân tố ẩn cho SVD

Chạy `python -m ai_engine.svd_model` trên MovieLens 100K (lọc phim dưới 5 rating, chia 80/20 theo từng user, `seed=42`, tách validation từ tập train):

| f | Val P@10 | Val RMSE | Test P@10 | Test RMSE |
|---:|---:|---:|---:|---:|
| 5 | 0.0978 | 1.0019 | 0.1546 | 0.9874 |
| **10** | **0.1016** | **0.9987** | **0.1719** | **0.9826** |
| 20 | 0.0976 | 1.0016 | 0.1605 | 0.9858 |
| 30 | 0.0902 | 1.0076 | 0.1532 | 0.9906 |
| 50 | 0.0734 | 1.0160 | 0.1363 | 0.9993 |

Chọn `SVD_FACTORS = 10` trong `ai_engine/config.py`.
