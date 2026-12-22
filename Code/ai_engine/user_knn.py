"""User-based Collaborative Filtering (độ tương đồng cosine, k láng giềng)  Người phụ trách: TV1 (Trần Hữu Nam).

Ý tưởng: tìm k user có "gu" giống mình nhất (cosine trên véc-tơ rating), rồi dự đoán điểm của một phim bằng
điểm trung bình của mình cộng độ lệch mà các láng giềng đã chấm phim đó:
    dự đoán(u, i) = TB(u) + tổng[ sim(u,v) * (r(v,i) - TB(v)) ] / tổng[ sim(u,v) ]   (v chạy qua láng giềng đã chấm phim i)
"""
from __future__ import annotations

import numpy as np

from . import config
from .base import BaseRecommender


class UserKNN(BaseRecommender):
    name = "cf"
    label = "User-based CF"

    def __init__(self) -> None:
        super().__init__()
        self.k = config.K_NEIGHBORS
        self.similarity = config.CF_SIMILARITY      # "cosine" (rating thô) hoặc "centered" (đã trừ trung bình user)
        self.shrink = config.CF_SHRINK              # 0 = tắt

    def fit(self, ratings, item_ids=None, movies=None):
        self._build_matrix(ratings, item_ids)
        return self

    def _neighbor_scores(self, user_id: int, shrink: float = 0.0):
        """Trả về (điểm dự đoán thang 1–5 hoặc NaN, trung bình của user). Không có lịch sử -> (toàn NaN, None)."""
        n_items = self.R.shape[1]
        row = self.user_index.get(int(user_id))
        if row is None or not self.has_history(user_id):
            return np.full(n_items, np.nan), None
        R = self.R
        M, means = self._user_stats()
        dev = np.where(M, R - means[:, None], 0.0)                 # r(v,i) - TB(v), 0 nếu chưa chấm
        X = dev if self.similarity == "centered" else R
        norms = np.linalg.norm(X, axis=1)
        if norms[row] == 0:                                        # user chấm toàn cùng một điểm: độ lệch = 0
            X, norms = R, np.linalg.norm(R, axis=1)
        denom = norms * norms[row]
        sims = np.divide(X @ X[row], denom, out=np.zeros(len(R)), where=denom > 0)   # cosine với mọi user
        sims[row] = 0.0                                            # không tự so với chính mình
        k = min(self.k, len(R) - 1)
        mean_u = float(means[row])
        if k < 1:
            return np.full(n_items, np.nan), mean_u
        masked = np.where(M, sims[:, None], -np.inf)               # chỉ xét người đã chấm phim đó
        top = np.argpartition(-masked, k - 1, axis=0)[:k]          # k láng giềng giống nhất cho TỪNG phim
        s = np.take_along_axis(masked, top, axis=0)
        s = np.where(s > 0, s, 0.0)                                # bỏ láng giềng không giống
        d = np.take_along_axis(dev, top, axis=0)
        den = s.sum(axis=0)
        pred = np.full(n_items, np.nan)
        ok = den > 0
        pred[ok] = mean_u + (s * d).sum(axis=0)[ok] / (den[ok] + shrink)
        return pred, mean_u

    def score_all(self, user_id: int) -> np.ndarray:
        return self._neighbor_scores(user_id, self.shrink)[0]      # shrink chỉ dùng để XẾP HẠNG

    def rating_predictions(self, user_id: int):
        pred, mean_u = self._neighbor_scores(user_id)
        fallback = mean_u if mean_u is not None else self.global_mean   # quy ước 5 trong base.py
        pred = np.where(np.isnan(pred), fallback, pred)
        return np.clip(pred, config.RATING_MIN, config.RATING_MAX)


def train_cf(ratings, item_ids=None, k: int | None = None) -> UserKNN:
    model = UserKNN()
    if k is not None:
        model.k = k
    return model.fit(ratings, item_ids)


def recommend_for_user(model: UserKNN, user_id: int, top_k: int = 10):
    """Top K phim chưa đánh giá: [(item_id, điểm dự đoán), ...]."""
    return model.recommend(user_id, top_k)
