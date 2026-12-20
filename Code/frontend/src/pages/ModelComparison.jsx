// Trang So sánh mô hình: tab chọn mô hình, bảng metric & biểu đồ nhóm trực quan
import { useEffect, useState } from "react";
import Status from "../components/Status.jsx";
import { API_URL, USE_MOCK, getModelMetrics } from "../services/api.js";

export default function ModelComparison() {
  const [metrics, setMetrics] = useState(null);
  const [activeTab, setActiveTab] = useState("cf");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [imgError, setImgError] = useState(false);

  useEffect(() => {
    let active = true;
    async function load() {
      try {
        setLoading(true);
        setError("");
        const data = await getModelMetrics();
        if (active) setMetrics(data);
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
  }, []);

  const rows = metrics?.models || [];

  return (
    <div>
      <div className="page-header">
        <div>
          <h1 className="page-title">📊 So sánh mô hình</h1>
          <p className="subtitle">
            Đánh giá thực nghiệm trên {metrics?.dataset || "MovieLens 100K"} (Top-{metrics?.top_k || 10})
          </p>
        </div>
      </div>

      <Status loading={loading} error={error} empty={!loading && !error && rows.length === 0} />

      {!loading && !error && rows.length > 0 && (
        <>
          <div className="tab-row">
            {rows.map((r) => (
              <button
                key={r.model}
                type="button"
                className={`tab-btn ${activeTab === r.model ? "active" : ""}`}
                onClick={() => setActiveTab(r.model)}
              >
                {r.short || r.label || r.model}
              </button>
            ))}
          </div>

          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Mô hình</th>
                  <th>Precision@10 ↑</th>
                  <th>Recall@10 ↑</th>
                  <th>F1-score ↑</th>
                  <th>RMSE ↓</th>
                  <th>MAE ↓</th>
                </tr>
              </thead>
              <tbody>
                {rows.map((r) => (
                  <tr key={r.model} className={activeTab === r.model ? "row-highlight" : ""}>
                    <td><strong>{r.label || r.model}</strong></td>
                    <td>{r.precision_at_10?.toFixed(3)}</td>
                    <td>{r.recall_at_10?.toFixed(3)}</td>
                    <td>{(r.f1_score ?? 0).toFixed(3)}</td>
                    <td>{r.rmse?.toFixed(3)}</td>
                    <td>{r.mae?.toFixed(3)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <div className="chart-card">
            <div style={{ display: "flex", justifyContent: "space-between", flexWrap: "wrap", gap: "0.75rem", marginBottom: "0.75rem" }}>
              <h2 style={{ margin: 0, fontSize: "1.1rem" }}>Biểu đồ so sánh</h2>
              <div className="chart-legend" style={{ margin: 0 }}>
                <span><i className="legend-dot" style={{ background: "#38bdf8" }} />Precision@10</span>
                <span><i className="legend-dot" style={{ background: "#8b5cf6" }} />Recall@10</span>
                <span><i className="legend-dot" style={{ background: "#f59e0b" }} />F1-score</span>
              </div>
            </div>

            {!USE_MOCK && !imgError ? (
              <img
                src={`${API_URL}/charts/model_comparison.png`}
                alt="Biểu đồ so sánh mô hình"
                style={{ maxWidth: "100%", borderRadius: 12 }}
                onError={() => setImgError(true)}
              />
            ) : (
              <div className="chart-groups">
                {rows.map((r) => {
                  const p = r.precision_at_10 || 0;
                  const rec = r.recall_at_10 || 0;
                  const f1 = r.f1_score || 0;
                  return (
                    <div key={r.model} className="chart-group">
                      <div className="chart-bars">
                        <div className="chart-bar-wrap">
                          <span className="chart-val">{p.toFixed(2)}</span>
                          <div className="chart-bar" style={{ height: `${Math.round(p * 150)}px`, background: "#38bdf8" }} />
                        </div>
                        <div className="chart-bar-wrap">
                          <span className="chart-val">{rec.toFixed(2)}</span>
                          <div className="chart-bar" style={{ height: `${Math.round(rec * 150)}px`, background: "#8b5cf6" }} />
                        </div>
                        <div className="chart-bar-wrap">
                          <span className="chart-val">{f1.toFixed(2)}</span>
                          <div className="chart-bar" style={{ height: `${Math.round(f1 * 150)}px`, background: "#f59e0b" }} />
                        </div>
                      </div>
                      <span className="subtitle" style={{ margin: 0, fontSize: "0.82rem" }}>
                        {r.short || r.model}
                      </span>
                    </div>
                  );
                })}
              </div>
            )}
          </div>
        </>
      )}
    </div>
  );
}
