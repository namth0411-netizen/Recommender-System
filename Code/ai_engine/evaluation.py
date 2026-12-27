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


def _get_k(k: int | None) -> int:
    return int(getattr(config, "TOP_K", 10) if k is None else k)


def _get_threshold(threshold: float | None) -> float:
    return float(getattr(config, "RELEVANT_THRESHOLD", 4.0) if threshold is None else threshold)


def precision_at_k(
    model,
    test: pd.DataFrame,
    k: int | None = None,
    threshold: float | None = None,
) -> float:
    """Tính Precision@K trung bình trên các user có ít nhất 1 phim phù hợp (rating >= threshold) trong tập test."""
    k_val = _get_k(k)
    thresh = _get_threshold(threshold)

    # Nhóm tập phim phù hợp (rating >= threshold) theo từng user
    relevant_df = test[test["rating"] >= thresh]
    user_relevant = relevant_df.groupby("user_id")["item_id"].apply(set)

    if user_relevant.empty:
        return 0.0

    precisions: list[float] = []
    for user_id, rel_items in user_relevant.items():
        recs = model.recommend(int(user_id), top_k=k_val)
        rec_items = [item_id for item_id, _ in recs]
        hits = sum(1 for item_id in rec_items if item_id in rel_items)
        precisions.append(hits / k_val)

    return float(np.mean(precisions)) if precisions else 0.0


def rmse(model, test: pd.DataFrame) -> float | None:
    """Tính RMSE trên tập test. Trả về None nếu mô hình không dự đoán rating (vd. Content-Based)."""
    if not getattr(model, "predicts_ratings", True):
        return None

    sq_errors: list[float] = []
    item_index = model.item_index

    for user_id, group in test.groupby("user_id"):
        preds = model.rating_predictions(int(user_id))
        if preds is None:
            return None

        for item_id, actual in zip(group["item_id"].to_numpy(), group["rating"].to_numpy()):
            col = item_index.get(int(item_id))
            if col is None:
                continue
            pred_val = float(preds[col])
            if np.isnan(pred_val):
                continue
            # Giới hạn điểm dự đoán về thang 1–5
            pred_val = float(np.clip(pred_val, 1.0, 5.0))
            diff = pred_val - float(actual)
            sq_errors.append(diff * diff)

    if not sq_errors:
        return None

    return float(np.sqrt(np.mean(sq_errors)))


def compare_models(
    models: dict,
    test: pd.DataFrame,
    k: int | None = None,
    threshold: float | None = None,
) -> dict:
    """Trả về {tên_mô_hình: {"label":..., "precision_at_10":..., "rmse":...}}."""
    k_val = _get_k(k)
    thresh = _get_threshold(threshold)
    p_key = f"precision_at_{k_val}"

    results: dict = {}
    for name, model in models.items():
        p_val = precision_at_k(model, test, k=k_val, threshold=thresh)
        r_val = rmse(model, test)
        results[name] = {
            "label": getattr(model, "label", name),
            p_key: round(p_val, 4),
            "rmse": round(r_val, 4) if r_val is not None else None,
        }
    return results


def export_metrics(
    results: dict,
    meta: dict,
    path: str | Path | None = None,
) -> Path:
    """Ghi outputs/metrics_summary.json."""
    default_path = getattr(config, "METRICS_PATH", Path("outputs/metrics_summary.json"))
    out_path = Path(default_path if path is None else path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    payload = {
        "meta": meta,
        "models": results,
    }
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    return out_path


def plot_comparison(
    results: dict,
    k: int | None = None,
    path: str | Path | None = None,
) -> Path:
    """Vẽ outputs/charts/model_comparison.png (matplotlib)."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    k_val = _get_k(k)
    p_key = f"precision_at_{k_val}"
    default_path = getattr(config, "COMPARISON_CHART_PATH", Path("outputs/charts/model_comparison.png"))
    out_path = Path(default_path if path is None else path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    labels = [info.get("label", name) for name, info in results.items()]
    precisions = [info.get(p_key, 0.0) or 0.0 for info in results.values()]
    rmses = [info.get("rmse") for info in results.values()]

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

    # Biểu đồ 1: Precision@K
    bars1 = axes[0].bar(labels, precisions, color="#2563eb", width=0.55)
    axes[0].set_title(f"Precision@{k_val} (cao hơn là tốt hơn)")
    axes[0].set_ylabel(f"Precision@{k_val}")
    axes[0].tick_params(axis="x", rotation=15)
    axes[0].grid(axis="y", linestyle="--", alpha=0.4)
    for bar, val in zip(bars1, precisions):
        axes[0].text(
            bar.get_x() + bar.get_width() / 2,
            val,
            f"{val:.4f}",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    # Biểu đồ 2: RMSE (chỉ vẽ các mô hình có dự đoán rating)
    rmse_labels = [lbl for lbl, r in zip(labels, rmses) if r is not None]
    rmse_vals = [r for r in rmses if r is not None]
    if rmse_vals:
        bars2 = axes[1].bar(rmse_labels, rmse_vals, color="#dc2626", width=0.55)
        axes[1].set_title("RMSE (thấp hơn là tốt hơn)")
        axes[1].set_ylabel("RMSE")
        axes[1].tick_params(axis="x", rotation=15)
        axes[1].grid(axis="y", linestyle="--", alpha=0.4)
        for bar, val in zip(bars2, rmse_vals):
            axes[1].text(
                bar.get_x() + bar.get_width() / 2,
                val,
                f"{val:.4f}",
                ha="center",
                va="bottom",
                fontsize=9,
            )
    else:
        axes[1].text(0.5, 0.5, "Không có dữ liệu RMSE", ha="center", va="center")
        axes[1].set_axis_off()

    fig.suptitle("So sánh các mô hình gợi ý phim", fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)

    return out_path