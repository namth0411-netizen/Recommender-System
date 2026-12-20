// Trang Gợi ý cho tôi: Chọn User, + User mới, Top 10 phim gợi ý & lịch sử tương tác
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { getGenreGradient } from "../components/MovieCard.jsx";
import Status from "../components/Status.jsx";
import { getRecommendations, getUserRatings } from "../services/api.js";
import { useUser } from "../UserContext.jsx";

const MODELS = [
  { value: "cf", label: "Collaborative Filtering (CF)" },
  { value: "svd", label: "SVD (Matrix Factorization)" },
  { value: "content", label: "Content-Based" },
  { value: "popularity", label: "Popularity-Based" },
];

export default function Recommendations() {
  const { users, selectedUserId, currentUser, selectUser, addUser } = useUser();
  const [model, setModel] = useState("cf");
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;
    async function load() {
      try {
        setLoading(true);
        setError("");
        const [recData, ratingHistory] = await Promise.all([
          getRecommendations(selectedUserId, model, 10),
          getUserRatings(selectedUserId),
        ]);
        if (!active) return;
        setResult(recData);
        setHistory(ratingHistory || []);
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
  }, [selectedUserId, model]);

  const items = result?.items || [];

  return (
    <div>
      <div className="page-header">
        <h1 className="page-title">💡 Gợi ý cho tôi</h1>
        <button type="button" className="btn" onClick={() => addUser()}>
          + User mới
        </button>
      </div>

      <div className="filter-row" style={{ gridTemplateColumns: "1fr 1fr", marginBottom: "1.25rem" }}>
        <div style={{ display: "flex", alignItems: "center", gap: "0.75rem" }}>
          <span style={{ color: "var(--muted)", whiteSpace: "nowrap" }}>Chọn người dùng:</span>
          <select
            className="select"
            style={{ flex: 1 }}
            value={selectedUserId}
            onChange={(e) => selectUser(e.target.value)}
          >
            {users.map((u) => (
              <option key={u.user_id} value={u.user_id}>
                {u.name || `User #${u.user_id}`} ({u.n_ratings} đánh giá)
              </option>
            ))}
          </select>
        </div>

        <div style={{ display: "flex", alignItems: "center", gap: "0.75rem" }}>
          <span style={{ color: "var(--muted)", whiteSpace: "nowrap" }}>Mô hình:</span>
          <select
            className="select"
            style={{ flex: 1 }}
            value={model}
            onChange={(e) => setModel(e.target.value)}
          >
            {MODELS.map((m) => (
              <option key={m.value} value={m.value}>
                {m.label}
              </option>
            ))}
          </select>
        </div>
      </div>

      {result?.fallback && (
        <div className="banner-warn">
          {currentUser?.name || `User #${selectedUserId}`} chưa có đánh giá nào (Cold-start). Hệ thống tự động dùng{" "}
          <strong>Popularity</strong> thay cho <strong>{result.requested_model}</strong>. Hãy chấm sao vài phim để kích hoạt gợi ý cá nhân hóa!
        </div>
      )}

      <Status
        loading={loading}
        error={error}
        empty={!loading && !error && items.length === 0}
        emptyText="Chưa có gợi ý nào cho user này."
      />

      {!loading && !error && items.length > 0 && (
        <div className="ranked-card">
          <div className="ranked-header">
            <strong>👑 Top 10 phim gợi ý cho bạn</strong>
            <span className="subtitle" style={{ margin: 0 }}>
              Mô hình: {result?.model?.toUpperCase()}
            </span>
          </div>

          {items.map((m, idx) => (
            <div key={m.movie_id} className="ranked-row">
              <div className="ranked-left">
                <span className="ranked-num">{idx + 1}.</span>
                {m.poster_url ? (
                  <img className="ranked-thumb" src={m.poster_url} alt={m.title} />
                ) : (
                  <div
                    className="ranked-thumb"
                    style={{ background: getGenreGradient(m.genres) }}
                  >
                    {m.genres?.[0]?.slice(0, 3) || "MV"}
                  </div>
                )}
                <div style={{ minWidth: 0 }}>
                  <div style={{ fontWeight: 600, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>
                    {m.title}
                  </div>
                  <div className="subtitle" style={{ fontSize: "0.78rem", margin: 0 }}>
                    {(m.genres || []).join(" • ")}
                  </div>
                </div>
              </div>

              <div className="ranked-right">
                <span style={{ color: "var(--accent)", fontWeight: 700 }}>
                  ★ {m.score ?? m.rating}
                </span>
                <Link to={`/movies/${m.movie_id}`} className="btn btn-secondary btn-sm">
                  Xem chi tiết
                </Link>
              </div>
            </div>
          ))}
        </div>
      )}

      <div className="info-card">
        <h3>Lịch sử tương tác của {currentUser?.name || `User #${selectedUserId}`}</h3>
        {history.length === 0 ? (
          <p className="subtitle" style={{ margin: 0 }}>
            Người dùng này chưa đánh giá phim nào. Hãy vào <Link to="/explore" style={{ color: "var(--primary-light)" }}>Khám phá</Link> để chấm sao!
          </p>
        ) : (
          <div className="genre-tags">
            {history.map((h) => (
              <Link key={h.movie_id} to={`/movies/${h.movie_id}`} className="tag">
                {h.movie?.title || `Phim #${h.movie_id}`} · ★ {h.rating}/5
              </Link>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
