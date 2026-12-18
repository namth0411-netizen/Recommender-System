// Trang Khám phá: tìm kiếm theo tên, lọc thể loại / năm / điểm đánh giá, sắp xếp & phân trang
import { useEffect, useState } from "react";
import MovieCard from "../components/MovieCard.jsx";
import Status from "../components/Status.jsx";
import { getMovies } from "../services/api.js";

const GENRES = [
  "Action",
  "Adventure",
  "Animation",
  "Children's",
  "Comedy",
  "Crime",
  "Drama",
  "Romance",
  "Sci-Fi",
  "Thriller",
];

export default function Explore() {
  const [searchInput, setSearchInput] = useState("");
  const [search, setSearch] = useState("");
  const [genre, setGenre] = useState("");
  const [year, setYear] = useState("");
  const [minRating, setMinRating] = useState("");
  const [sort, setSort] = useState("popular");
  const [page, setPage] = useState(1);
  const [data, setData] = useState({ items: [], total: 0, page: 1, page_size: 10 });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;
    async function load() {
      try {
        setLoading(true);
        setError("");
        const res = await getMovies({
          page,
          pageSize: 10,
          search,
          genre,
          year,
          minRating,
          sort,
        });
        if (active) setData(res);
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
  }, [page, search, genre, year, minRating, sort]);

  const totalPages = Math.max(1, Math.ceil((data.total || 0) / (data.page_size || 10)));

  function handleSearchSubmit(e) {
    e.preventDefault();
    setSearch(searchInput);
    setPage(1);
  }

  return (
    <div>
      <div className="page-header">
        <h1 className="page-title">🔍 Khám phá phim</h1>
        <span className="tag">Tổng: {data.total} phim</span>
      </div>

      <form className="search-bar" onSubmit={handleSearchSubmit}>
        <input
          className="input"
          type="text"
          placeholder="Tìm kiếm phim..."
          value={searchInput}
          onChange={(e) => {
            setSearchInput(e.target.value);
            setSearch(e.target.value);
            setPage(1);
          }}
        />
        <button type="submit" className="btn" aria-label="Tìm kiếm">
          🔍
        </button>
      </form>

      <div className="filter-row">
        <select
          className="select"
          value={genre}
          onChange={(e) => {
            setGenre(e.target.value);
            setPage(1);
          }}
        >
          <option value="">Tất cả thể loại</option>
          {GENRES.map((g) => (
            <option key={g} value={g}>
              {g}
            </option>
          ))}
        </select>

        <select
          className="select"
          value={year}
          onChange={(e) => {
            setYear(e.target.value);
            setPage(1);
          }}
        >
          <option value="">Năm phát hành</option>
          <option value="2020+">2020 trở lại đây</option>
          <option value="2010-2019">2010 – 2019</option>
          <option value="2000-2009">2000 – 2009</option>
          <option value="<2000">Trước 2000</option>
        </select>

        <select
          className="select"
          value={minRating}
          onChange={(e) => {
            setMinRating(e.target.value);
            setPage(1);
          }}
        >
          <option value="">Điểm đánh giá</option>
          <option value="8.5">Từ 8.5★ trở lên</option>
          <option value="8.0">Từ 8.0★ trở lên</option>
          <option value="7.0">Từ 7.0★ trở lên</option>
        </select>

        <select
          className="select"
          value={sort}
          onChange={(e) => {
            setSort(e.target.value);
            setPage(1);
          }}
        >
          <option value="popular">Sắp xếp: Phổ biến</option>
          <option value="rating">Điểm cao nhất</option>
          <option value="newest">Mới nhất</option>
          <option value="title">Tên A → Z</option>
        </select>
      </div>

      <Status
        loading={loading}
        error={error}
        empty={!loading && !error && data.items.length === 0}
        emptyText="Không tìm thấy phim phù hợp."
      />

      {!loading && !error && data.items.length > 0 && (
        <>
          <div className="movie-grid">
            {data.items.map((m) => (
              <MovieCard key={m.movie_id} movie={m} />
            ))}
          </div>

          <div className="pagination">
            <button
              type="button"
              className="btn btn-secondary"
              disabled={page <= 1}
              onClick={() => setPage((p) => p - 1)}
            >
              ← Trang trước
            </button>
            <span>
              Trang {page} / {totalPages}
            </span>
            <button
              type="button"
              className="btn btn-secondary"
              disabled={page >= totalPages}
              onClick={() => setPage((p) => p + 1)}
            >
              Trang sau →
            </button>
          </div>
        </>
      )}
    </div>
  );
}
