// Mọi lời gọi API nằm ở đây (TV4). Contract: docs/API_CONTRACT.md
export const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

// TODO(TV4): hàm request(path, options) dùng fetch, ném lỗi kèm nội dung "detail" của backend

export const getMovies = (/* { page, pageSize, search, genre } */) => { /* TODO(TV4) GET /movies */ };
export const getMovie = (/* id */) => { /* TODO(TV4) GET /movies/{id} */ };
export const getUsers = (/* limit */) => { /* TODO(TV4) GET /users */ };
export const createUser = () => { /* TODO(TV4) POST /users */ };
export const getUserRatings = (/* userId */) => { /* TODO(TV4) GET /users/{id}/ratings */ };
export const postRating = (/* userId, movieId, rating */) => { /* TODO(TV4) POST /ratings */ };
export const getRecommendations = (/* userId, model, topK */) => { /* TODO(TV4) GET /recommendations/{id} */ };
export const getModelMetrics = () => { /* TODO(TV4) GET /models/metrics */ };
