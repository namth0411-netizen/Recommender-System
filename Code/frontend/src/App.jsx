// Thanh điều hướng MovieMind + chọn user (+ nút "+ User mới") + Routes cho các trang
import { NavLink, Route, Routes } from "react-router-dom";
import { UserProvider, useUser } from "./UserContext.jsx";
import Home from "./pages/Home.jsx";
import Explore from "./pages/Explore.jsx";
import MovieDetail from "./pages/MovieDetail.jsx";
import Recommendations from "./pages/Recommendations.jsx";
import ModelComparison from "./pages/ModelComparison.jsx";
import About from "./pages/About.jsx";

function Layout() {
  const { users, selectedUserId, currentUser, selectUser, addUser, loadingUsers } = useUser();

  async function handleAddUser() {
    try {
      await addUser();
    } catch (err) {
      alert(err.message || "Không tạo được user mới");
    }
  }

  return (
    <div className="app-shell">
      <header className="navbar">
        <NavLink to="/" className="brand">
          <span className="brand-icon">🎬</span>
          <span>MovieMind</span>
        </NavLink>

        <nav className="nav-links">
          <NavLink to="/" end className={({ isActive }) => `nav-link ${isActive ? "active" : ""}`}>
            Trang chủ
          </NavLink>
          <NavLink to="/explore" className={({ isActive }) => `nav-link ${isActive ? "active" : ""}`}>
            Khám phá
          </NavLink>
          <NavLink to="/recommendations" className={({ isActive }) => `nav-link ${isActive ? "active" : ""}`}>
            Gợi ý cho tôi
          </NavLink>
          <NavLink to="/comparison" className={({ isActive }) => `nav-link ${isActive ? "active" : ""}`}>
            So sánh mô hình
          </NavLink>
          <NavLink to="/about" className={({ isActive }) => `nav-link ${isActive ? "active" : ""}`}>
            About
          </NavLink>
        </nav>

        <div className="user-bar">
          <div className="user-pill">
            <span className="user-avatar">
              {(currentUser?.name || `U${selectedUserId}`).charAt(0).toUpperCase()}
            </span>
            <select
              className="user-select"
              value={selectedUserId}
              onChange={(e) => selectUser(e.target.value)}
              disabled={loadingUsers}
              aria-label="Chọn người dùng"
            >
              {users.map((u) => (
                <option key={u.user_id} value={u.user_id}>
                  {u.name || `User #${u.user_id}`} ({u.n_ratings})
                </option>
              ))}
            </select>
          </div>
          <button type="button" className="btn btn-sm" onClick={handleAddUser}>
            + User mới
          </button>
        </div>
      </header>

      <main className="main-content">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/explore" element={<Explore />} />
          <Route path="/movies/:id" element={<MovieDetail />} />
          <Route path="/recommendations" element={<Recommendations />} />
          <Route path="/comparison" element={<ModelComparison />} />
          <Route path="/about" element={<About />} />
        </Routes>
      </main>

      <footer className="footer">
        © 2026 MovieMind · Đề tài 48 · Hệ thống Gợi ý Phim Thông Minh
      </footer>
    </div>
  );
}

export default function App() {
  return (
    <UserProvider>
      <Layout />
    </UserProvider>
  );
}
