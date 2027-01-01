"""Thông số dùng chung cho phần AI (chỉ là hằng số, ai cần chốt thì sửa tại đây).

Các thông số TODO được chốt sau khi chạy thử và ghi vào sheet ThongSo_Chot của file Excel.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # thư mục Code/
DATA_DIR = Path(os.environ.get("ML100K_DIR", ROOT / "data" / "raw" / "ml-100k"))
OUTPUT_DIR = ROOT / "outputs"
CHART_DIR = OUTPUT_DIR / "charts"
METRICS_PATH = OUTPUT_DIR / "metrics_summary.json"           # evaluation.export_metrics ghi vào đây (backend đọc file này)
COMPARISON_CHART_PATH = CHART_DIR / "model_comparison.png"   # evaluation.plot_comparison ghi vào đây

# ----- đã thống nhất -----
SEED = 42                 # random seed dùng chung
TEST_RATIO = 0.2          # chia 80/20 theo từng user
TOP_K = 10                # K trong Precision@K và số phim hiển thị
RELEVANT_THRESHOLD = 4.0  # phim "phù hợp" = rating >= 4 trong tập test
RATING_MIN, RATING_MAX = 1, 5

# ----- cần chốt sau khi thử -----
CF_SIMILARITY = "cosine"      # đã chốt: "cosine" (tùy chọn "centered" để thử ở tuần 3)
K_NEIGHBORS = 100              # đã chốt: số láng giềng k của user-based CF (chọn trên tập kiểm định, seed=42)
CF_SHRINK = 20.0              # đã chốt: thu nhỏ điểm phim ít láng giềng khi xếp hạng (0 = tắt)
SVD_FACTORS = 10              # đã chốt: số nhân tố ẩn f của SVD (chọn trên tập val, seed=42)
MIN_MOVIE_RATINGS = 5         # đã chốt: loại phim có dưới 5 rating (333 phim, mất 0,71% rating)
POPULARITY_MIN_VOTES = 10     # TODO(TV2): m trong công thức điểm có trọng số
