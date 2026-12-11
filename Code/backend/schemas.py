"""Schema request/response của API (xem docs/API_CONTRACT.md).  TV3 sở hữu, TV4 đọc để làm frontend."""
from typing import Literal, Optional

from pydantic import BaseModel, Field

ModelName = Literal["cf", "svd", "popularity", "content"]


class Movie(BaseModel):
    """movie_id, title, release_date, genres (list), poster_url"""
    # TODO(TV3)


class MovieList(BaseModel):
    """items, total, page, page_size"""
    # TODO(TV3)


class RatingIn(BaseModel):
    """user_id, movie_id, rating (số nguyên 1–5)"""
    # TODO(TV3)


class RatingOut(BaseModel):
    """như RatingIn + timestamp"""
    # TODO(TV3)


class UserOut(BaseModel):
    """user_id, source, n_ratings"""
    # TODO(TV3)


class RecommendedMovie(BaseModel):
    """như Movie + score"""
    # TODO(TV3)


class RecommendationOut(BaseModel):
    """user_id, model, requested_model, fallback, items"""
    # TODO(TV3)
