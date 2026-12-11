"""Đánh giá và so sánh các mô hình.  Người phụ trách: TV2 (Phạm Viết Thắng).

Chỉ số chính: Precision@K (K=10, phim phù hợp = rating >= 4 trong tập test). Bổ sung: RMSE.
Mọi mô hình phải fit trên CÙNG tập train và đánh giá trên CÙNG tập test.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from . import config


def precision_at_k(model, test: pd.DataFrame, k: int | None = None, threshold: float | None = None) -> float:
    # TODO(TV2)
    raise NotImplementedError


def rmse(model, test: pd.DataFrame) -> float | None:
    """None nếu mô hình không dự đoán rating (Content-Based)."""
    # TODO(TV2)
    raise NotImplementedError


def compare_models(models: dict, test: pd.DataFrame, k: int | None = None, threshold: float | None = None) -> dict:
    """Trả về {tên_mô_hình: {"label":..., "precision_at_10":..., "rmse":...}}."""
    # TODO(TV2)
    raise NotImplementedError


def export_metrics(results: dict, meta: dict, path: str | Path | None = None) -> Path:
    """Ghi outputs/metrics_summary.json."""
    # TODO(TV2)
    raise NotImplementedError


def plot_comparison(results: dict, k: int | None = None, path: str | Path | None = None) -> Path:
    """Vẽ outputs/charts/model_comparison.png (matplotlib)."""
    # TODO(TV2)
    raise NotImplementedError
