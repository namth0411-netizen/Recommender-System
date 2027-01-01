"""Chạy so sánh các mô hình trên cùng train/test -> outputs/metrics_summary.json + outputs/charts/model_comparison.png.

Chạy:  python run_benchmark.py            (dữ liệu trong data/raw/ml-100k/)
Người phụ trách: TV2 (Phạm Viết Thắng).
"""
import argparse
from pathlib import Path

from ai_engine import config
from ai_engine.data_loader import (
    inspect_dataset,
    load_movielens,
    preprocess_ratings,
    train_test_split_per_user,
)
from ai_engine.evaluation import compare_models, export_metrics, plot_comparison
from ai_engine.recommender_service import MODEL_CLASSES


def main() -> None:
    parser = argparse.ArgumentParser(description="Chạy benchmark so sánh các mô hình gợi ý phim.")
    parser.add_argument(
        "--data-dir",
        type=str,
        default=str(getattr(config, "DATA_DIR", "data/raw/ml-100k")),
        help="Đường dẫn thư mục chứa dữ liệu MovieLens 100K (u.data, u.item).",
    )
    parser.add_argument(
        "--k",
        type=int,
        default=getattr(config, "TOP_K", getattr(config, "K", 10)),
        help="Giá trị K cho Precision@K (mặc định: 10).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=getattr(config, "RANDOM_SEED", getattr(config, "SEED", 42)),
        help="Random seed cho chia train/test (mặc định: 42).",
    )
    args = parser.parse_args()

    print("=== 1. ĐỌC VÀ TIỀN XỬ LÝ DỮ LIỆU (BENCHMARK ĐỘC LẬP) ===")
    ratings, movies = load_movielens(Path(args.data_dir))
    inspect_dataset(ratings, movies)

    min_ratings = getattr(config, "MIN_MOVIE_RATINGS", 5)
    ratings = preprocess_ratings(ratings, min_movie_ratings=min_ratings)
    print(f"Sau tiền xử lý (lọc phim >= {min_ratings} ratings): {len(ratings)} ratings.")

    print(f"\n=== 2. CHIA TRAIN/TEST (80/20 THEO TỪNG USER, SEED={args.seed}) ===")
    test_ratio = getattr(config, "TEST_RATIO", 0.2)
    train_df, test_df = train_test_split_per_user(
        ratings,
        test_ratio=test_ratio,
        seed=args.seed,
    )
    print(f"Tập train: {len(train_df)} ratings | Tập test: {len(test_df)} ratings")

    print("\n=== 3. HUẤN LUYỆN CÁC MÔ HÌNH SẴN CÓ ===")
    item_ids = sorted(movies["item_id"].unique().tolist()) if "item_id" in movies.columns else None
    trained_models = {}
    for model_name, model_cls in MODEL_CLASSES.items():
        try:
            print(f"-> Đang huấn luyện mô hình: {model_name} ...")
            model = model_cls()
            model.fit(train_df, item_ids=item_ids, movies=movies)
            trained_models[model_name] = model
            print(f"   [OK] Hoàn thành {model_name}")
        except NotImplementedError:
            print(f"   [BỎ QUA] {model_name} chưa được cài đặt xong (NotImplementedError).")
        except Exception as e:
            print(f"   [LỖI] Không thể huấn luyện {model_name}: {e}")

    if not trained_models:
        print("\nKhông có mô hình nào huấn luyện thành công. Dừng benchmark.")
        return

    rel_threshold = getattr(config, "RELEVANT_THRESHOLD", getattr(config, "RELEVANCE_THRESHOLD", 4.0))
    print(f"\n=== 4. ĐÁNH GIÁ VÀ SO SÁNH (K={args.k}, NGƯỠNG={rel_threshold}) ===")
    results = compare_models(
        models=trained_models,
        test=test_df,
        k=args.k,
        threshold=rel_threshold,
    )

    p_key = f"precision_at_{args.k}"
    print("\n=== BẢNG KẾT QUẢ SO SÁNH ===")
    for name, metrics in results.items():
        p_at_k = metrics.get(p_key, "N/A")
        rmse_val = metrics.get("rmse", "N/A")
        print(f"- {name:15s} | Precision@{args.k}: {p_at_k} | RMSE: {rmse_val}")

    outputs_dir = Path(getattr(config, "OUTPUTS_DIR", "outputs"))
    metrics_path = outputs_dir / "metrics_summary.json"
    chart_path = outputs_dir / "charts" / "model_comparison.png"

    meta = {
        "k": args.k,
        "threshold": rel_threshold,
        "test_ratio": test_ratio,
        "seed": args.seed,
        "min_movie_ratings": min_ratings,
        "n_train": int(len(train_df)),
        "n_test": int(len(test_df)),
    }

    export_metrics(results=results, meta=meta, path=metrics_path)
    plot_comparison(results=results, k=args.k, path=chart_path)

    print("\n=== HOÀN TẤT BENCHMARK ===")
    print(f"Đã lưu JSON:    {metrics_path}")
    print(f"Đã lưu biểu đồ: {chart_path}")


if __name__ == "__main__":
    main()