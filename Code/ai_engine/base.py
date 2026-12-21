"""Giao diện chung của mọi mô hình gợi ý (CF, SVD, Popularity, Content-Based).  Người phụ trách: TV1.

QUY ƯỚC CHUNG (cả nhóm tuân theo; muốn đổi phải báo cả nhóm):
 1. Dữ liệu vào: DataFrame ratings có cột user_id, item_id, rating (số nguyên). AI luôn dùng item_id;
    lớp API đổi sang movie_id khi trả về cho frontend.
 2. Mô hình khởi tạo không cần tham số (model = Lớp()); tham số lấy từ config.py.
 3. fit(ratings, item_ids, movies): huấn luyện chỉ trên ratings được đưa vào, trả về chính self.
    item_ids là danh sách mọi phim; mọi mảng điểm đều theo đúng thứ tự item_ids.
    Đầu hàm fit, gọi self._build_matrix(ratings, item_ids) để có self.R, self.item_ids, self.user_index...
 4. score_all(user_id): mảng float dài len(item_ids), điểm cao hơn = tốt hơn, NaN nếu không tính được.
    Có thể chứa phim đã chấm (recommend() sẽ loại). User chưa biết thì trả toàn NaN, không báo lỗi.
 5. rating_predictions(user_id): mảng điểm thang 1–5, KHÔNG có NaN. Chỗ mô hình không dự đoán được thì thay
    bằng điểm trung bình của user; user không có lịch sử thì dùng điểm trung bình toàn tập train.
    Trả None nếu predicts_ratings = False (vd. Content-Based).
 6. recommend(user_id, top_k): list [(item_id, điểm)] giảm dần, không chứa phim user đã chấm.
    Đã cài sẵn ở lớp này từ score_all; các mô hình không tự viết lại.
 7. update_user(user_id, item_id, rating): cập nhật tại chỗ (không huấn luyện lại toàn bộ); user mới cũng xử lý được.
    has_history(user_id) = True nếu user có ít nhất 1 rating. Mô hình có thống kê tính sẵn (vd. Popularity)
    phải ghi đè update_user và gọi super().update_user(...) trước.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import config


class BaseRecommender:
    name = "base"            # khóa dùng trong API: cf | svd | popularity | content
    label = "Base"           # tên hiển thị
    predicts_ratings = True  # False nếu điểm không nằm trên thang 1–5 (vd. Content-Based) -> không tính RMSE

    # ------------------------------------------------------------------ dùng chung
    def _build_matrix(self, ratings: pd.DataFrame, item_ids=None) -> None:
        """Dựng ma trận rating dày R (user x phim, 0 = chưa chấm) và các chỉ mục."""
        ids = item_ids if item_ids is not None else ratings.item_id.unique()
        self.item_ids = np.array(sorted({int(i) for i in ids}))
        self.item_index = {int(i): j for j, i in enumerate(self.item_ids)}
        users = sorted(int(u) for u in ratings.user_id.unique())
        self.user_index = {u: j for j, u in enumerate(users)}
        self.R = np.zeros((len(users), len(self.item_ids)))
        rows = ratings.user_id.map(self.user_index)
        cols = ratings.item_id.map(self.item_index)
        ok = cols.notna().to_numpy()                       # bỏ rating của phim không có trong item_ids
        self.R[rows[ok].astype(int).to_numpy(), cols[ok].astype(int).to_numpy()] = ratings.rating.to_numpy()[ok]
        self.global_mean = float(ratings.rating.mean())

    def _set_rating(self, user_id: int, item_id: int, rating: float):
        """Ghi rating vào R (thêm hàng nếu user mới). Trả về chỉ số hàng; None nếu phim không có trong item_ids."""
        j = self.item_index.get(int(item_id))
        if j is None:
            return None
        row = self.user_index.get(int(user_id))
        if row is None:
            row = self.R.shape[0]
            self.user_index[int(user_id)] = row
            self.R = np.vstack([self.R, np.zeros((1, self.R.shape[1]))])
        self.R[row, j] = float(rating)
        return row

    def _user_stats(self):
        """(M, means): M = ô đã chấm, means = điểm trung bình của từng user (0 nếu chưa chấm gì)."""
        M = self.R > 0
        cnt = M.sum(axis=1)
        means = np.where(cnt > 0, self.R.sum(axis=1) / np.maximum(cnt, 1), 0.0)
        return M, means

    def user_mean(self, user_id: int) -> float:
        """Điểm trung bình của user; nếu user chưa có rating thì dùng trung bình toàn tập train."""
        row = self.user_index.get(int(user_id))
        if row is None or not (self.R[row] > 0).any():
            return self.global_mean
        r = self.R[row]
        return float(r[r > 0].mean())

    # ------------------------------------------------------------------ giao diện chung
    def fit(self, ratings: pd.DataFrame, item_ids=None, movies: pd.DataFrame | None = None):
        """Huấn luyện trên tập train (cột user_id, item_id, rating). item_ids: danh sách mọi phim. Trả về self."""
        raise NotImplementedError

    def update_user(self, user_id: int, item_id: int, rating: float) -> None:
        """Live Retrain: đưa rating mới vào mô hình ngay, user mới cũng phải xử lý được."""
        self._set_rating(user_id, item_id, rating)

    def has_history(self, user_id: int) -> bool:
        row = self.user_index.get(int(user_id))
        return row is not None and bool((self.R[row] > 0).any())

    def score_all(self, user_id: int) -> np.ndarray:
        """Điểm cho mọi phim theo thứ tự item_ids (NaN nếu không tính được)."""
        raise NotImplementedError

    def rating_predictions(self, user_id: int) -> np.ndarray | None:
        """Điểm dự đoán thang 1–5 để tính RMSE; None nếu mô hình không dự đoán rating."""
        raise NotImplementedError

    def recommend(self, user_id: int, top_k: int | None = None) -> list[tuple[int, float]]:
        """Top K [(item_id, điểm)], không chứa phim user đã đánh giá."""
        k = config.TOP_K if top_k is None else top_k
        scores = np.asarray(self.score_all(user_id), dtype=float).copy()
        row = self.user_index.get(int(user_id))
        if row is not None:
            scores[self.R[row] > 0] = np.nan                # loại phim đã chấm
        order = np.argsort(-np.nan_to_num(scores, nan=-np.inf), kind="stable")
        return [(int(self.item_ids[j]), float(scores[j])) for j in order[:k] if not np.isnan(scores[j])]
