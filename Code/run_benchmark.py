"""Chạy so sánh các mô hình trên cùng train/test -> outputs/metrics_summary.json + outputs/charts/model_comparison.png.

Chạy:  python run_benchmark.py            (dữ liệu trong data/raw/ml-100k/)
Người phụ trách: TV2 (Phạm Viết Thắng).
"""
import argparse

from ai_engine import config
from ai_engine.data_loader import inspect_dataset, load_movielens, preprocess_ratings, train_test_split_per_user
from ai_engine.evaluation import compare_models, export_metrics, plot_comparison
from ai_engine.recommender_service import MODEL_CLASSES


def main() -> None:
    # TODO(TV2): đọc dữ liệu -> chia train/test -> fit các mô hình -> compare_models -> export_metrics -> plot_comparison
    raise NotImplementedError


if __name__ == "__main__":
    main()
