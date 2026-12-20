// Trang About: giới thiệu MovieMind, nguồn dữ liệu MovieLens/TMDB và công nghệ sử dụng
export default function About() {
  return (
    <div>
      <div className="page-header">
        <h1 className="page-title">ⓘ About</h1>
      </div>

      <div className="info-card" style={{ marginBottom: "1.25rem", display: "flex", justifyContent: "space-between", alignItems: "center", gap: "1.5rem", flexWrap: "wrap" }}>
        <div style={{ maxWidth: 640 }}>
          <div style={{ display: "flex", alignItems: "center", gap: "0.75rem", marginBottom: "0.75rem" }}>
            <span className="brand-icon" style={{ width: 42, height: 42, fontSize: "1.35rem" }}>🎬</span>
            <div>
              <h2 style={{ margin: 0 }}>MovieMind</h2>
              <p className="subtitle" style={{ margin: 0 }}>Khám phá phim – Cá nhân hóa gợi ý</p>
            </div>
          </div>
          <p style={{ color: "#cbd5e1", margin: 0 }}>
            MovieMind là website khám phá và gợi ý phim dựa trên các mô hình AI hiện đại (Collaborative Filtering, SVD, Content-Based và Popularity), hỗ trợ đánh giá sao trực tiếp (Live Retrain) và xử lý người dùng mới (Cold-start).
          </p>
        </div>
        <div style={{ fontSize: "4rem" }} aria-hidden="true">🍿🎞️</div>
      </div>

      <div className="detail-cards-grid">
        <div className="info-card">
          <h3>Nguồn dữ liệu</h3>
          <div style={{ display: "flex", alignItems: "center", gap: "0.75rem", marginBottom: "0.75rem" }}>
            <span className="tmdb-badge">TMDB</span>
            <span style={{ fontSize: "0.9rem", color: "#cbd5e1" }}>
              Dữ liệu phim &amp; poster được cung cấp bởi The Movie Database (TMDB) và tập MovieLens 100K.
            </span>
          </div>
          <p className="subtitle" style={{ margin: 0 }}>
            This product uses the TMDB API but is not endorsed or certified by TMDB.
          </p>
        </div>

        <div className="info-card">
          <h3>Công nghệ sử dụng</h3>
          <div className="genre-tags">
            <span className="tag">React 18 + Vite</span>
            <span className="tag">React Router v6</span>
            <span className="tag">Python + FastAPI</span>
            <span className="tag">SQLite</span>
            <span className="tag">Machine Learning (CF / SVD)</span>
          </div>
        </div>
      </div>
    </div>
  );
}
