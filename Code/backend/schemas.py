"""Schema request/response của API (xem docs/API_CONTRACT.md).  TV3 sở hữu, TV4 đọc để làm frontend."""
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field, StrictInt

ModelName = Literal["cf", "svd", "popularity", "content"]


class Movie(BaseModel):
    movie_id: int
    title: str
    release_date: Optional[str] = None
    genres: list[str]
    poster_url: Optional[str] = None


class MovieList(BaseModel):
    items: list[Movie]
    total: int
    page: int
    page_size: int


class RatingIn(BaseModel):
    model_config = ConfigDict(extra="forbid")

    user_id: StrictInt = Field(..., gt=0)
    movie_id: StrictInt = Field(..., gt=0)
    rating: StrictInt = Field(..., ge=1, le=5)


class RatingOut(BaseModel):
    user_id: int
    movie_id: int
    rating: int
    timestamp: int


class UserRatingOut(RatingOut):
    movie: Optional[Movie] = None


class UserOut(BaseModel):
    user_id: int
    source: str
    n_ratings: int


class RecommendedMovie(Movie):
    score: float


class RecommendationOut(BaseModel):
    user_id: int
    model: ModelName
    requested_model: ModelName
    fallback: bool
    items: list[RecommendedMovie]
