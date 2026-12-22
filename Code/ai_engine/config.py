"""Thông số dùng chung cho phần AI (chỉ là hằng số, ai cần chốt thì sửa tại đây).

Các thông số TODO được chốt sau khi chạy thử và ghi vào sheet ThongSo_Chot của file Excel.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # thư mục Code/
DATA_DIR = Path(os.environ.get("ML100K_DIR", ROOT / "data" / "raw" / "ml-100k"))
OUTPUT_DIR = ROOT / "outputs"
CHART_DIR = OUTPUT_DIR / "charts"

# ----- đã thống nhất -----
SEED = 42                 # random seed dùng chung
TEST_RATIO = 0.2          # chia 80/20 theo từng user
TOP_K = 10                # K trong Precision@K và số phim hiển thị
RELEVANT_THRESHOLD = 4.0  # phim "phù hợp" = rating >= 4 trong tập test
RATING_MIN, RATING_MAX = 1, 5

# ----- cần chốt sau khi thử -----
CF_SIMILARITY = "cosine"      # TODO(TV1): "cosine" hoặc "centered"
K_NEIGHBORS = 30              # TODO(TV1): số láng giềng của user-based CF (chốt ở tuần 3 sau khi thử)
CF_SHRINK = 0.0               # tùy chọn thử ở tuần 3: thu nhỏ điểm phim ít láng giềng (0 = tắt)
SVD_FACTORS = 20              # TODO(TV1): số nhân tố ẩn f của SVD
MIN_MOVIE_RATINGS = 5         # đã chốt: loại phim có dưới 5 rating (333 phim, mất 0,71% rating)
POPULARITY_MIN_VOTES = 10     # TODO(TV2): m trong công thức điểm có trọng số
