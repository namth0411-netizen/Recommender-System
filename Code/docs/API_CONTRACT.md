# API contract (TV3 ↔ TV4)

Base URL: `http://localhost:8000` · tài liệu tự sinh: `/docs` · lỗi trả JSON `{"detail": "..."}` (404 không tìm thấy, 422 dữ liệu không hợp lệ).

| Method | Endpoint | Mô tả |
|--------|----------|-------|
| GET | `/health` | Kiểm tra server |
| GET | `/movies?page=1&page_size=24&search=&genre=` | Danh sách phim (phân trang, tìm theo tên, lọc thể loại) |
| GET | `/movies/{movie_id}` | Chi tiết một phim |
| GET | `/users?limit=100&offset=0` | Danh sách user kèm số rating |
| POST | `/users` | Tạo user mới (nút “+ User mới”) |
| GET | `/users/{user_id}/ratings` | Lịch sử rating của user |
| POST | `/ratings` | Gửi rating (1–5, số nguyên); ghi đè nếu đã chấm; cập nhật mô hình ngay (Live Retrain) |
| GET | `/recommendations/{user_id}?model=cf&top_k=10` | Top K gợi ý. `model`: `cf` \| `svd` \| `popularity` \| `content` |
| GET | `/models/metrics` | Kết quả so sánh mô hình (`outputs/metrics_summary.json`) |
| GET | `/charts/model_comparison.png` | Biểu đồ so sánh mô hình |

## Dạng dữ liệu (đề xuất, TV3 và TV4 chốt với nhau)
- Movie: `{movie_id, title, release_date, genres: [..], poster_url}`
- POST /ratings: body `{user_id, movie_id, rating}` → 201 `{user_id, movie_id, rating, timestamp}`
- GET /recommendations: `{user_id, model, requested_model, fallback, items: [Movie + score]}`;
  `fallback = true` nghĩa là user chưa có rating nên dùng Popularity thay thế (cold-start).
