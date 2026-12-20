// Trang chủ: Hero Carousel phim nổi bật + lưới Phim nổi bật (Popularity)
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import MovieCard, { getGenreGradient } from "../components/MovieCard.jsx";
import Status from "../components/Status.jsx";
import { getRecommendations } from "../services/api.js";
import { useUser } from "../UserContext.jsx";

export default function Home() {
  const { selectedUserId } = useUser();
  const [movies, setMovies] = useState([]);
  const [heroIdx, setHeroIdx] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;
    async function load() {
      try {
        setLoading(true);
        setError("");
        const data = await getRecommendations(selectedUserId, "popularity", 10);
        if (active) setMovies(data.items || []);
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
  }, [selectedUserId]);

  const heroSlides = movies.slice(0, 4);
  const activeHero = heroSlides[heroIdx] || heroSlides[0];

  useEffect(() => {
    if (heroSlides.length <= 1) return;
    const timer = setInterval(() => {
      setHeroIdx((prev) => (prev + 1) % heroSlides.length);
    }, 5000);
    return () => clearInterval(timer);
  }, [heroSlides.length]);

  return (
    <div>
      {activeHero && (
        <section
          className="hero-carousel"
          style={!activeHero.backdrop_url ? { background: getGenreGradient(activeHero.genres) } : undefined}
        >
          {activeHero.backdrop_url && (
            <img
              className="hero-backdrop"
              src={activeHero.backdrop_url}
              alt={activeHero.title}
            />
          )}
          <div className="hero-overlay" />
          <div className="hero-content">
            <h1 className="hero-title">{activeHero.title}</h1>
            <div className="hero-rating">
              <span>★ {activeHero.rating || activeHero.score}/10 (TMDB)</span>
            </div>
            <p className="hero-desc">{activeHero.overview || "Khám phá bộ phim nổi bật được đề xuất."}</p>
            <Link to={`/movies/${activeHero.movie_id}`} className="btn">
              Xem chi tiết →
            </Link>
          </div>

          {heroSlides.length > 1 && (
            <div className="hero-dots">
              {heroSlides.map((slide, idx) => (
                <button
                  key={slide.movie_id}
                  type="button"
                  className={`hero-dot ${idx === heroIdx ? "active" : ""}`}
                  onClick={() => setHeroIdx(idx)}
                  aria-label={`Slide ${idx + 1}`}
                />
              ))}
            </div>
          )}
        </section>
      )}

      <div className="page-header">
        <h2 className="page-title">
          <span style={{ color: "var(--accent)" }}>★</span> Phim nổi bật
        </h2>
        <Link to="/explore" style={{ color: "var(--primary-light)", fontWeight: 600 }}>
          Xem thêm →
        </Link>
      </div>

      <Status loading={loading} error={error} empty={!loading && !error && movies.length === 0} />

      {!loading && !error && movies.length > 0 && (
        <div className="movie-grid">
          {movies.slice(0, 5).map((m) => (
            <MovieCard key={m.movie_id} movie={m} />
          ))}
        </div>
      )}
    </div>
  );
}
