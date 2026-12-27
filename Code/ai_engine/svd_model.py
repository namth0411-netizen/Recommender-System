"""SVD / Matrix Factorization (số nhân tố ẩn f), hỗ trợ cập nhật nhanh khi có rating mới.
Người phụ trách: TV3 (Nguyễn Thanh Liêm).

Trừ trung bình từng user trên ma trận rating, phân rã R_c ≈ U_f * Sigma_f * V_f^T,
đặt P = U_f * Sigma_f và Q = V_f. Dự đoán: r_hat(u, i) = mu_u + p_u . q_i.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import config
from .base import BaseRecommender


class SVDRecommender(BaseRecommender):
    name = "svd"
    label = "SVD (Matrix Factorization)"
    predicts_ratings = True

    def __init__(self, n_factors: int | None = None, damping: float = 1.0) -> None:
        super().__init__()
        self.n_factors = int(config.SVD_FACTORS if n_factors is None else n_factors)
        self.damping = float(damping)
        self.effective_factors = 0
        self.item_ids = np.zeros(0, dtype=int)
        self.item_index: dict[int, int] = {}
        self.user_index: dict[int, int] = {}
        self.R = np.zeros((0, 0), dtype=float)
        self.global_mean = 3.0
        self.active_items = np.zeros(0, dtype=bool)
        self.user_centers = np.zeros(0, dtype=float)
        self.user_factors = np.zeros((0, 0), dtype=float)
        self.item_factors = np.zeros((0, 0), dtype=float)

    def _center(self, vals: np.ndarray) -> float:
        """Trung bình của user; nếu tất cả điểm giống nhau thì kéo nhẹ về global_mean."""
        n = len(vals)
        if n == 0:
            return float(self.global_mean)
        mean = float(vals.mean())
        if n > 1 and float(np.sum((vals - mean) ** 2)) > 1e-12:
            return mean
        return float((float(vals.sum()) + self.damping * self.global_mean) / (n + self.damping))

    def fit(self, ratings: pd.DataFrame, item_ids=None, movies: pd.DataFrame | None = None) -> "SVDRecommender":
        if ratings is None or ratings.empty:
            ids = item_ids if item_ids is not None else []
            self.item_ids = np.array(sorted({int(i) for i in ids}), dtype=int)
            self.item_index = {int(i): j for j, i in enumerate(self.item_ids)}
            self.user_index = {}
            self.R = np.zeros((0, len(self.item_ids)), dtype=float)
            self.global_mean = 3.0
            self.effective_factors = 0
            self.active_items = np.zeros(len(self.item_ids), dtype=bool)
            self.user_centers = np.zeros(0, dtype=float)
            self.user_factors = np.zeros((0, 0), dtype=float)
            self.item_factors = np.zeros((len(self.item_ids), 0), dtype=float)
            return self

        self._build_matrix(ratings, item_ids)
        n_users, n_items = self.R.shape
        mask = self.R > 0
        self.active_items = mask.any(axis=0)
        self.user_centers = np.array([self._center(self.R[u, mask[u]]) for u in range(n_users)], dtype=float)

        centered = np.where(mask, self.R - self.user_centers[:, None], 0.0)
        f = min(self.n_factors, n_users, n_items)
        if f == 0:
            self.effective_factors = 0
            self.user_factors = np.zeros((n_users, 0), dtype=float)
            self.item_factors = np.zeros((n_items, 0), dtype=float)
            return self

        u, s, vt = np.linalg.svd(centered, full_matrices=False)
        self.effective_factors = int(f)
        self.user_factors = (u[:, :f] * s[:f]).copy()
        self.item_factors = vt[:f, :].T.copy()
        return self

    def score_all(self, user_id: int) -> np.ndarray:
        if not self.has_history(user_id) or self.effective_factors == 0:
            return np.full(len(self.item_ids), np.nan, dtype=float)
        row = self.user_index[int(user_id)]
        raw = self.user_centers[row] + self.item_factors @ self.user_factors[row]
        return np.where(self.active_items, raw, np.nan).astype(float)

    def rating_predictions(self, user_id: int) -> np.ndarray:
        scores = self.score_all(user_id)
        preds = np.where(np.isnan(scores), self.user_mean(user_id), scores)
        return np.clip(preds, config.RATING_MIN, config.RATING_MAX)

    def update_user(self, user_id: int, item_id: int, rating: float) -> None:
        """Cập nhật nhanh bằng phép chiếu fold-in, giữ nguyên nhân tố ẩn của phim."""
        row = self._set_rating(user_id, item_id, rating)
        if row is None:
            return
        self.active_items[self.item_index[int(item_id)]] = True

        r_u = self.R[row]
        cols = np.flatnonzero(r_u > 0)
        mu_u = self._center(r_u[cols])

        if row == len(self.user_centers):
            self.user_centers = np.append(self.user_centers, mu_u)
        else:
            self.user_centers[row] = mu_u

        if self.effective_factors > 0:
            p_u = (r_u[cols] - mu_u) @ self.item_factors[cols]
            if row == len(self.user_factors):
                self.user_factors = np.vstack([self.user_factors, p_u.reshape(1, -1)])
            else:
                self.user_factors[row] = p_u
        elif row == len(self.user_factors):
            self.user_factors = np.zeros((row + 1, 0), dtype=float)


def train_svd(ratings: pd.DataFrame, item_ids=None, n_factors: int | None = None) -> SVDRecommender:
    return SVDRecommender(n_factors=n_factors).fit(ratings, item_ids)


def recommend_svd(model: SVDRecommender, user_id: int, top_k: int = 10) -> list[tuple[int, float]]:
    return model.recommend(user_id, top_k=top_k)


if __name__ == "__main__":
    from .data_loader import load_movielens, preprocess_ratings, train_test_split_per_user
    from .evaluation import precision_at_k, rmse

    raw, movies = load_movielens()
    data = preprocess_ratings(raw)
    item_ids = sorted(int(i) for i in movies.item_id)
    train_full, test_df = train_test_split_per_user(data, config.TEST_RATIO, config.SEED)
    train_sub, val_df = train_test_split_per_user(train_full, config.TEST_RATIO, config.SEED)

    print(f"{'f':>4} | {'Val P@10':>10} | {'Val RMSE':>10} | {'Test P@10':>10} | {'Test RMSE':>10}")
    print("-" * 56)
    best_f, best_score = None, (-1.0, float("inf"))
    for f in (5, 10, 20, 30, 50):
        m_val = train_svd(train_sub, item_ids, n_factors=f)
        vp = precision_at_k(m_val, val_df, config.TOP_K, config.RELEVANT_THRESHOLD)
        vr = rmse(m_val, val_df)
        m_test = train_svd(train_full, item_ids, n_factors=f)
        tp = precision_at_k(m_test, test_df, config.TOP_K, config.RELEVANT_THRESHOLD)
        tr = rmse(m_test, test_df)
        print(f"{f:>4} | {vp:>10.4f} | {vr:>10.4f} | {tp:>10.4f} | {tr:>10.4f}")
        key = (round(vp, 6), -vr)
        if key > best_score:
            best_score, best_f = key, f
    print(f"Chon f = {best_f}")
