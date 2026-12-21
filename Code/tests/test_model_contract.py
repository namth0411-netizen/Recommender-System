"""Mọi mô hình phải qua bộ test này trước khi đưa vào recommender_service (TV1 chạy khi review)."""
import numpy as np
import pandas as pd
import pytest

from ai_engine import config
from ai_engine.data_loader import GENRES
from ai_engine.recommender_service import MODEL_CLASSES


def toy_data():
    rng = np.random.RandomState(0)
    item_ids = list(range(1, 41))
    rows = [(u, int(i), int(rng.randint(1, 6)))
            for u in range(1, 31) for i in rng.choice(item_ids, 12, replace=False)]
    ratings = pd.DataFrame(rows, columns=["user_id", "item_id", "rating"])
    movies = pd.DataFrame({"item_id": item_ids})
    for g in GENRES:
        movies[g] = (rng.rand(len(item_ids)) < 0.2).astype(int)
    movies["genres"] = [[g for g in GENRES if row[g]] for _, row in movies.iterrows()]
    return ratings, item_ids, movies


@pytest.fixture(params=list(MODEL_CLASSES.items()), ids=lambda p: p[0])
def fitted(request):
    ratings, item_ids, movies = toy_data()
    model = MODEL_CLASSES[request.param[0]]()           # phải khởi tạo được không cần tham số
    assert model.fit(ratings, item_ids, movies) is model # fit trả về chính nó
    return model, ratings, item_ids


def test_score_all(fitted):
    model, ratings, item_ids = fitted
    s = np.asarray(model.score_all(1), dtype=float)
    assert s.shape == (len(item_ids),)                   # đúng thứ tự và độ dài item_ids


def test_recommend_top_k_sorted_no_seen(fitted):
    model, ratings, item_ids = fitted
    seen = set(ratings[ratings.user_id == 1].item_id)
    rec = model.recommend(1, top_k=10)
    ids = [i for i, _ in rec]
    scores = [s for _, s in rec]
    assert 0 < len(rec) <= 10
    assert set(ids) <= set(item_ids) and not (set(ids) & seen)
    assert scores == sorted(scores, reverse=True)


def test_rating_predictions(fitted):
    model, ratings, item_ids = fitted
    p = model.rating_predictions(1)
    if not model.predicts_ratings:
        assert p is None
    else:
        p = np.asarray(p, dtype=float)
        assert p.shape == (len(item_ids),) and not np.isnan(p).any()
        assert p.min() >= config.RATING_MIN and p.max() <= config.RATING_MAX


def test_unknown_user_does_not_crash(fitted):
    model, *_ = fitted
    assert model.has_history(99999) is False
    assert isinstance(model.recommend(99999, top_k=10), list)


def test_update_user_new_user(fitted):
    model, ratings, item_ids = fitted
    for item in (1, 2, 3):
        model.update_user(5000, item, 5)
    assert model.has_history(5000)
    ids = [i for i, _ in model.recommend(5000, top_k=10)]
    assert not (set(ids) & {1, 2, 3})
