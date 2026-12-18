// Trang Chi tiết phim: poster TMDB/gradient, metadata, chấm sao theo User & nguồn TMDB
import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { getGenreGradient } from "../components/MovieCard.jsx";
import StarRating from "../components/StarRating.jsx";
import Status from "../components/Status.jsx";
import { getMovie, getUserRatings, postRating } from "../services/api.js";
import { useUser } from "../UserContext.jsx";

export default function MovieDetail() {
  const { id } = useParams();
  const { selectedUserId, currentUser, refreshUsers } = useUser();
  const [movie, setMovie] = useState(null);
  const [userRating, setUserRating] = useState(0);
  const [imgError, setImgError] = useState(false);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;
    async function load() {
      try {
        setLoading(true);
        setError("");
        setMessage("");
        setImgError(false);
        const [movieData, ratings] = await Promise.all([
          getMovie(id),
          getUserRatings(selectedUserId),
        ]);
        if (!active) return;
        setMovie(movieData);
        const found = ratings.find((r) => r.movie_id === Number(id));
        setUserRating(found ? found.rating : 0);
      } catch (err) {
        if (active) setError(err.message);
      } finally {
        if (active) setLoading(false);
      }
    }
    load();
    return () => {
      active = false;
    };
  }, [id, selectedUserId]);

  async function handleRate(star) {
    try {
      setSaving(true);
      setMessage("");
      setError("");
      await postRating(selectedUserId, id, star);
      setUserRating(star);
      setMessage(`Đã lưu đánh giá ${star}/5 sao cho ${currentUser?.name || `User #${selectedUserId}`}.`);
      await refreshUsers();
    } catch (err) {
      setError(err.message);
    } finally {
      setSaving(false);
    }
  }

  const showPoster = Boolean(movie?.poster_url) && !imgError;

  return (
    <div>
      <div className="page-header">
        <Link to="/explore" className="btn btn-secondary">
          ← Quay lại Khám phá
        </Link>
      </div>

      <Status loading={loading} error={error} empty={!loading && !error && !movie} />

      {!loading && movie && (
        <>
          <div className="detail-hero">
            <div
              className="movie-poster"
              style={{
                borderRadius: 12,
                background: showPoster ? undefined : getGenreGradient(movie.genres),
              }}
            >
              {showPoster ? (
                <img
                  src={movie.poster_url}
                  alt={movie.title}
                  onError={() => setImgError(true)}
                />
              ) : (
                <div className="poster-fallback">
                  <span className="poster-genre">{movie.genres?.[0] || "Movie"}</span>
                  <span className="poster-title-mini">{movie.title}</span>
                </div>
              )}
            </div>

            <div>
              <h1 style={{ margin: "0 0 0.4rem" }}>{movie.title}</h1>
              <div className="hero-rating" style={{ marginBottom: "0.4rem" }}>
                <span>★ {movie.rating || "N/A"}/10 (TMDB)</span>
                {movie.vote_count && (
                  <span style={{ color: "var(--muted)", fontWeight: 400, fontSize: "0.85rem" }}>
                    ({movie.vote_count} đánh giá)
                  </span>
                )}
              </div>

              <p className="subtitle" style={{ marginBottom: "0.85rem" }}>
                {movie.year || movie.release_date} • {movie.runtime || "120 phút"} • {(movie.genres || []).join(", ")}
              </p>

              <p style={{ color: "#cbd5e1", marginBottom: "1rem" }}>
                {movie.overview || "Chưa có mô tả cho bộ phim này."}
              </p>

              <div className="genre-tags" style={{ marginBottom: "1.25rem" }}>
                {(movie.genres || []).map((g) => (
                  <span key={g} className="tag">
                    {g}
                  </span>
                ))}
              </div>

              <div style={{ paddingTop: "0.75rem", borderTop: "1px solid var(--border)" }}>
                <div style={{ fontWeight: 600, marginBottom: "0.4rem" }}>
                  ★ Đánh giá phim ({currentUser?.name || `User #${selectedUserId}`})
                </div>
                <StarRating value={userRating} onRate={handleRate} disabled={saving} />
              </div>

              {message && <div className="banner-success">{message}</div>}
            </div>
          </div>

          <div className="detail-cards-grid">
            <div className="info-card">
              <h3>Thông tin chi tiết</h3>
              <div className="meta-list">
                <div className="meta-item">
                  <span className="meta-label">Đạo diễn:</span>
                  <span>{movie.director || "Đang cập nhật"}</span>
                </div>
                <div className="meta-item">
                  <span className="meta-label">Diễn viên:</span>
                  <span>{movie.cast || "Đang cập nhật"}</span>
                </div>
                <div className="meta-item">
                  <span className="meta-label">Quốc gia:</span>
                  <span>{movie.country || "USA"}</span>
                </div>
                <div className="meta-item">
                  <span className="meta-label">Thời lượng:</span>
                  <span>{movie.runtime || "Chưa rõ"}</span>
                </div>
              </div>
            </div>

            <div className="info-card">
              <h3>Nguồn dữ liệu</h3>
              <div style={{ display: "flex", alignItems: "center", gap: "0.75rem", marginBottom: "0.75rem" }}>
                <span className="tmdb-badge">TMDB</span>
                <span className="subtitle" style={{ margin: 0 }}>The Movie Database</span>
              </div>
              {movie.tmdb_id && (
                <a
                  href={`https://www.themoviedb.org/movie/${movie.tmdb_id}`}
                  target="_blank"
                  rel="noreferrer"
                  style={{ color: "var(--primary-light)", fontWeight: 600, fontSize: "0.9rem" }}
                >
                  Xem trên TMDB ↗
                </a>
              )}
            </div>
          </div>

          <div className="info-card">
            <h3>Nội dung phim</h3>
            <p style={{ margin: 0, color: "#cbd5e1" }}>
              {movie.overview || "Đang cập nhật nội dung chi tiết cho bộ phim này."}
            </p>
          </div>
        </>
      )}
    </div>
  );
}
