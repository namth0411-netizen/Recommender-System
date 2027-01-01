import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ai_engine import config
from ai_engine.data_loader import load_movielens, preprocess_ratings, train_test_split_per_user
from ai_engine.evaluation import precision_at_k, rmse
from ai_engine.user_knn import UserKNN

N_USERS = 200   # chấm trên 200 user đầu cho nhanh

ratings, movies = load_movielens()
ratings = preprocess_ratings(ratings)
item_ids = sorted(int(i) for i in movies.item_id)

train_full, _ = train_test_split_per_user(ratings)
train_sub, val = train_test_split_per_user(train_full, config.TEST_RATIO, config.SEED + 1)
val = val[val.user_id.isin(sorted(val.user_id.unique())[:N_USERS])]

print(f"{'k':>4} {'shrink':>7} | {'Val P@10':>9} {'Val RMSE':>9}")
best = None
for k in (20, 30, 50, 100):
    for shrink in (0.0, 5.0, 10.0, 20.0):
        model = UserKNN()
        model.k, model.shrink = k, shrink
        model.fit(train_sub, item_ids)
        p = precision_at_k(model, val, config.TOP_K, config.RELEVANT_THRESHOLD)
        r = rmse(model, val)
        print(f"{k:>4} {shrink:>7.1f} | {p:>9.4f} {r:>9.4f}", flush=True)
        if best is None or p > best[0]:
            best = (p, k, shrink)
print(f"\nPrecision@10 cao nhất trên tập kiểm định: k = {best[1]}, shrink = {best[2]}  ({best[0]:.4f})")
