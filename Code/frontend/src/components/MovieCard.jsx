// Thẻ phim: ảnh poster TMDB (poster_url), nếu thiếu/lỗi thì ô màu chuyển sắc (gradient) theo thể loại đầu tiên
import { useState } from "react";
import { Link } from "react-router-dom";

const GENRE_GRADIENTS = {
  Action: "linear-gradient(135deg, #ef4444, #7f1d1d)",
  Adventure: "linear-gradient(135deg, #f97316, #7c2d12)",
  Animation: "linear-gradient(135deg, #ec4899, #831843)",
  "Children's": "linear-gradient(135deg, #f59e0b, #78350f)",
  Comedy: "linear-gradient(135deg, #eab308, #713f12)",
  Crime: "linear-gradient(135deg, #475569, #0f172a)",
  Drama: "linear-gradient(135deg, #6366f1, #1e1b4b)",
  Romance: "linear-gradient(135deg, #f43f5e, #881337)",
  "Sci-Fi": "linear-gradient(135deg, #06b6d4, #164e63)",
  Thriller: "linear-gradient(135deg, #8b5cf6, #3b0764)",
};

export function getGenreGradient(genres) {
  const first = genres?.[0] || "Drama";
  return GENRE_GRADIENTS[first] || "linear-gradient(135deg, #7c3aed, #1e1b4b)";
}

export default function MovieCard({ movie }) {
  const [imgError, setImgError] = useState(false);
  const firstGenre = movie.genres?.[0] || "Movie";
  const gradient = getGenreGradient(movie.genres);
  const showPoster = Boolean(movie.poster_url) && !imgError;
  const displayRating = movie.rating ?? movie.score;

  return (
    <Link to={`/movies/${movie.movie_id}`} className="movie-card">
      <div className="movie-poster" style={showPoster ? undefined : { background: gradient }}>
        {showPoster ? (
          <img
            src={movie.poster_url}
            alt={movie.title}
            onError={() => setImgError(true)}
            loading="lazy"
          />
        ) : (
          <div className="poster-fallback">
            <span className="poster-genre">{firstGenre}</span>
            <span className="poster-title-mini">{movie.title}</span>
          </div>
        )}
      </div>

      <div className="movie-info">
        <h3 className="movie-title" title={movie.title}>
          {movie.title}
        </h3>
        <div className="movie-rating-row">
          <span>★ {displayRating ? Number(displayRating).toFixed(1) : "N/A"}</span>
          {movie.year && <span className="movie-year">{movie.year}</span>}
        </div>
      </div>
    </Link>
  );
}
