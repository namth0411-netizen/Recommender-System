# Dữ liệu

1. Tải **MovieLens 100K**: https://grouplens.org/datasets/movielens/100k/ (file `ml-100k.zip`).
2. Giải nén vào `data/raw/` sao cho có `data/raw/ml-100k/u.data` và `data/raw/ml-100k/u.item`.

- `u.data`: 100.000 rating, phân tách bằng tab: `user_id  item_id  rating  timestamp`
- `u.item`: 1.682 phim, phân tách bằng `|`, mã hóa latin-1: `item_id | title | release_date | video_release_date | imdb_url | 19 cờ thể loại`

File sinh ra khi chạy (không commit): `data/app.db`, `data/movie_posters.csv`.
