// Mọi lời gọi API nằm ở đây (TV4). Contract: docs/API_CONTRACT.md
export const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";
export const USE_MOCK = import.meta.env.VITE_USE_MOCK !== "false";

// ---------------- Dữ liệu mẫu phong phú (kèm poster TMDB + metadata) ----------------
const MOCK_MOVIES = [
  {
    movie_id: 1,
    tmdb_id: 693134,
    title: "Dune: Part Two",
    release_date: "01-Mar-2024",
    year: 2024,
    genres: ["Sci-Fi", "Adventure", "Drama"],
    rating: 8.8,
    vote_count: "14.2K",
    runtime: "166 phút",
    director: "Denis Villeneuve",
    cast: "Timothée Chalamet, Zendaya, Rebecca Ferguson",
    country: "USA",
    overview: "Cuộc chiến tiếp diễn trên hành tinh Arrakis đầy cát và quyền lực khi Paul Atreides hợp lực cùng người Fremen.",
    poster_url: "https://image.tmdb.org/t/p/w500/1pdfLvkbY9ohJlCjQH2CZjjYVvJ.jpg",
    backdrop_url: "https://image.tmdb.org/t/p/w1280/xOMo8BRK7PfcJv9JCnx7s5hj0PX.jpg",
  },
  {
    movie_id: 2,
    tmdb_id: 157336,
    title: "Interstellar",
    release_date: "07-Nov-2014",
    year: 2014,
    genres: ["Sci-Fi", "Adventure", "Drama"],
    rating: 8.7,
    vote_count: "12.5K",
    runtime: "169 phút",
    director: "Christopher Nolan",
    cast: "Matthew McConaughey, Anne Hathaway, Jessica Chastain",
    country: "USA",
    overview: "Một nhóm phi hành gia du hành qua lỗ sâu không gian để tìm kiếm một hành tinh mới cho nhân loại khi Trái Đất dần cạn kiệt sự sống.",
    poster_url: "https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg",
    backdrop_url: "https://image.tmdb.org/t/p/w1280/xJHokMbljvjADYdit5fK5VQsXEG.jpg",
  },
  {
    movie_id: 3,
    tmdb_id: 27205,
    title: "Inception",
    release_date: "16-Jul-2010",
    year: 2010,
    genres: ["Action", "Sci-Fi", "Thriller"],
    rating: 8.8,
    vote_count: "18.1K",
    runtime: "148 phút",
    director: "Christopher Nolan",
    cast: "Leonardo DiCaprio, Joseph Gordon-Levitt, Elliot Page",
    country: "USA",
    overview: "Một tên trộm chuyên đánh cắp bí mật từ tiềm thức qua giấc mơ được giao nhiệm vụ cấy ghép ý tưởng vào tâm trí mục tiêu.",
    poster_url: "https://image.tmdb.org/t/p/w500/oYuLEt3zVCKq57qu2F8dT7NIa6f.jpg",
    backdrop_url: "https://image.tmdb.org/t/p/w1280/8ZTVqvKDQ8emSGUEMjsS4yHAwrp.jpg",
  },
  {
    movie_id: 4,
    tmdb_id: 155,
    title: "The Dark Knight",
    release_date: "18-Jul-2008",
    year: 2008,
    genres: ["Action", "Crime", "Drama"],
    rating: 9.0,
    vote_count: "21.4K",
    runtime: "152 phút",
    director: "Christopher Nolan",
    cast: "Christian Bale, Heath Ledger, Aaron Eckhart",
    country: "USA",
    overview: "Batman đối đầu với tên tội phạm thiên tài Joker đang đẩy thành phố Gotham vào hỗn loạn.",
    poster_url: "https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg",
    backdrop_url: "https://image.tmdb.org/t/p/w1280/nMKdUUepR0i5zn0y1T4CsSB5chy.jpg",
  },
  {
    movie_id: 5,
    tmdb_id: 872585,
    title: "Oppenheimer",
    release_date: "21-Jul-2023",
    year: 2023,
    genres: ["Drama", "Thriller"],
    rating: 8.8,
    vote_count: "9.8K",
    runtime: "180 phút",
    director: "Christopher Nolan",
    cast: "Cillian Murphy, Emily Blunt, Robert Downey Jr.",
    country: "USA",
    overview: "Câu chuyện về nhà vật lý J. Robert Oppenheimer và vai trò của ông trong dự án Manhattan phát triển bom nguyên tử.",
    poster_url: "https://image.tmdb.org/t/p/w500/8Gxv8gSFCU0XGDykEGv7zR1n2ua.jpg",
    backdrop_url: "https://image.tmdb.org/t/p/w1280/fm6KqXpk3M2HVveHwCrBSSBaO0V.jpg",
  },
  {
    movie_id: 6,
    tmdb_id: 414906,
    title: "The Batman",
    release_date: "04-Mar-2022",
    year: 2022,
    genres: ["Action", "Crime", "Drama"],
    rating: 7.8,
    vote_count: "10.3K",
    runtime: "176 phút",
    director: "Matt Reeves",
    cast: "Robert Pattinson, Zoë Kravitz, Paul Dano",
    country: "USA",
    overview: "Trong năm thứ hai hành hiệp, Batman điều tra chuỗi án mạng bí ẩn nhắm vào giới tinh hoa của Gotham.",
    poster_url: "https://image.tmdb.org/t/p/w500/74xTEgt7R36Fpooo50r9T25onhq.jpg",
    backdrop_url: "https://image.tmdb.org/t/p/w1280/b0PlSFdDwbyK0cf5RxwDpaOJQvQ.jpg",
  },
  {
    movie_id: 7,
    tmdb_id: 634649,
    title: "Spider-Man: No Way Home",
    release_date: "17-Dec-2021",
    year: 2021,
    genres: ["Action", "Adventure", "Sci-Fi"],
    rating: 8.7,
    vote_count: "19.5K",
    runtime: "148 phút",
    director: "Jon Watts",
    cast: "Tom Holland, Zendaya, Benedict Cumberbatch",
    country: "USA",
    overview: "Danh tính Spider-Man bị tiết lộ khiến đa vũ trụ nứt vỡ, kéo theo các phản diện từ những thế giới khác.",
    poster_url: "https://image.tmdb.org/t/p/w500/1g0dhYtq4irTY1GPXvft6k4YLjm.jpg",
    backdrop_url: "https://image.tmdb.org/t/p/w1280/14QbnygCuTO0vl7CAFmPf1fgZfV.jpg",
  },
  {
    movie_id: 8,
    tmdb_id: 13,
    title: "Forrest Gump",
    release_date: "06-Jul-1994",
    year: 1994,
    genres: ["Comedy", "Drama", "Romance"],
    rating: 8.8,
    vote_count: "16.4K",
    runtime: "142 phút",
    director: "Robert Zemeckis",
    cast: "Tom Hanks, Robin Wright, Gary Sinise",
    country: "USA",
    overview: "Hành trình cuộc đời phi thường của chàng trai có chỉ số IQ thấp nhưng trái tim thuần hậu qua nhiều cột mốc lịch sử nước Mỹ.",
    poster_url: "https://image.tmdb.org/t/p/w500/arw2vcBveWOVZr6pxd9XTd1TdQa.jpg",
    backdrop_url: "https://image.tmdb.org/t/p/w1280/ghgfzbEV7kbpbi1O8eIILf39v3A.jpg",
  },
  {
    movie_id: 9,
    tmdb_id: 550,
    title: "Fight Club",
    release_date: "15-Oct-1999",
    year: 1999,
    genres: ["Drama", "Thriller"],
    rating: 8.8,
    vote_count: "15.2K",
    runtime: "139 phút",
    director: "David Fincher",
    cast: "Brad Pitt, Edward Norton, Helena Bonham Carter",
    country: "USA",
    overview: "Một nhân viên văn phòng mất ngủ cùng tay buôn xà phòng lập nên câu lạc bộ đánh nhau ngầm.",
    poster_url: "https://image.tmdb.org/t/p/w500/pB8BM7pdSp6B6Ih7QZ4DrQ3PmJK.jpg",
    backdrop_url: "https://image.tmdb.org/t/p/w1280/hZkgoQYus5vegHoetLkCJzb17zJ.jpg",
  },
  {
    movie_id: 10,
    tmdb_id: 603,
    title: "The Matrix",
    release_date: "31-Mar-1999",
    year: 1999,
    genres: ["Action", "Sci-Fi"],
    rating: 8.7,
    vote_count: "17.8K",
    runtime: "136 phút",
    director: "Lana Wachowski, Lilly Wachowski",
    cast: "Keanu Reeves, Laurence Fishburne, Carrie-Anne Moss",
    country: "USA",
    overview: "Lập trình viên Neo phát hiện thế giới thực chất là một mô phỏng máy tính do AI kiểm soát.",
    poster_url: "https://image.tmdb.org/t/p/w500/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg",
    backdrop_url: "https://image.tmdb.org/t/p/w1280/l4QHerTSbMI7qgvasqxP36pqjN6.jpg",
  },
  {
    movie_id: 11,
    tmdb_id: 98,
    title: "Gladiator",
    release_date: "05-May-2000",
    year: 2000,
    genres: ["Action", "Adventure", "Drama"],
    rating: 8.5,
    vote_count: "11.9K",
    runtime: "155 phút",
    director: "Ridley Scott",
    cast: "Russell Crowe, Joaquin Phoenix, Connie Nielsen",
    country: "USA",
    overview: "Vị tướng La Mã Maximus bị phản bội trở thành đấu sĩ và tìm đường báo thù hoàng đế tàn bạo.",
    poster_url: "https://image.tmdb.org/t/p/w500/ty8TGRuvJLPUmAR1H1nRIsgwvim.jpg",
    backdrop_url: "https://image.tmdb.org/t/p/w1280/6WBIzCgmDCYrqh64yDREGeDk9d.jpg",
  },
  {
    movie_id: 12,
    tmdb_id: 597,
    title: "Titanic",
    release_date: "19-Dec-1997",
    year: 1997,
    genres: ["Drama", "Romance"],
    rating: 7.9,
    vote_count: "20.1K",
    runtime: "194 phút",
    director: "James Cameron",
    cast: "Leonardo DiCaprio, Kate Winslet, Billy Zane",
    country: "USA",
    overview: "Chuyện tình vượt giai cấp giữa Jack và Rose trên chuyến tàu định mệnh RMS Titanic.",
    poster_url: "https://image.tmdb.org/t/p/w500/9xjZS2rlVxm8SFx8kPC3aIGCOYQ.jpg",
    backdrop_url: "https://image.tmdb.org/t/p/w1280/rzdPqYx7Um4FUZeD8wpXqjAUcEm.jpg",
  },
  {
    movie_id: 13,
    tmdb_id: 299534,
    title: "Avengers: Endgame",
    release_date: "26-Apr-2019",
    year: 2019,
    genres: ["Action", "Adventure", "Sci-Fi"],
    rating: 8.4,
    vote_count: "24.6K",
    runtime: "181 phút",
    director: "Anthony Russo, Joe Russo",
    cast: "Robert Downey Jr., Chris Evans, Scarlett Johansson",
    country: "USA",
    overview: "Nhóm Avengers tập hợp lần cuối để đảo ngược cú búng tay của Thanos và khôi phục vũ trụ.",
    poster_url: "https://image.tmdb.org/t/p/w500/or06FN3Dka5tukK1e9sl16pB3iy.jpg",
    backdrop_url: "https://image.tmdb.org/t/p/w1280/7RyHsO4yDXtBv1zUU3mTpHeQ0d5.jpg",
  },
  {
    movie_id: 14,
    tmdb_id: 372058,
    title: "Your Name.",
    release_date: "26-Aug-2016",
    year: 2016,
    genres: ["Animation", "Drama", "Romance"],
    rating: 8.6,
    vote_count: "11.2K",
    runtime: "106 phút",
    director: "Makoto Shinkai",
    cast: "Ryunosuke Kamiki, Mone Kamishiraishi",
    country: "Japan",
    overview: "Hai cô cậu học sinh ở hai vùng đất khác nhau bỗng nhiên hoán đổi thân xác qua những giấc mơ.",
    poster_url: "https://image.tmdb.org/t/p/w500/q719jXXEzOoYaps6babgKnONONX.jpg",
    backdrop_url: "https://image.tmdb.org/t/p/w1280/dIWwZW7dJJtqC6CgWzYkNVKIUm8.jpg",
  },
  {
    movie_id: 15,
    tmdb_id: 862,
    title: "Toy Story (Fallback Demo)",
    release_date: "22-Nov-1995",
    year: 1995,
    genres: ["Animation", "Children's", "Comedy"],
    rating: 8.3,
    vote_count: "17.4K",
    runtime: "81 phút",
    director: "John Lasseter",
    cast: "Tom Hanks, Tim Allen",
    country: "USA",
    overview: "Phim minh họa trạng thái thiếu poster (poster_url = null) để kiểm thử ô màu gradient dự phòng theo thể loại.",
    poster_url: null,
    backdrop_url: null,
  },
];

const mockUsers = [
  { user_id: 1, name: "Vinh Nguyễn", source: "movielens", n_ratings: 4 },
  { user_id: 2, name: "Thanh Liêm", source: "movielens", n_ratings: 2 },
  { user_id: 3, name: "Hữu Nam", source: "movielens", n_ratings: 1 },
  { user_id: 944, name: "Khách mới (Cold-start)", source: "web", n_ratings: 0 },
];

const mockRatings = {
  1: [
    { user_id: 1, movie_id: 2, rating: 5, timestamp: 1734400000 },
    { user_id: 1, movie_id: 3, rating: 5, timestamp: 1734400100 },
    { user_id: 1, movie_id: 4, rating: 4, timestamp: 1734400200 },
    { user_id: 1, movie_id: 10, rating: 5, timestamp: 1734400300 },
  ],
  2: [
    { user_id: 2, movie_id: 12, rating: 4, timestamp: 1734300000 },
    { user_id: 2, movie_id: 14, rating: 5, timestamp: 1734300100 },
  ],
  3: [{ user_id: 3, movie_id: 11, rating: 4, timestamp: 1734200000 }],
  944: [],
};

const MOCK_METRICS = {
  dataset: "MovieLens 100K",
  top_k: 10,
  models: [
    { model: "cf", label: "Collaborative Filtering (Memory-Based)", short: "Collaborative Filtering", precision_at_10: 0.742, recall_at_10: 0.691, f1_score: 0.715, rmse: 0.948, mae: 0.746 },
    { model: "svd", label: "SVD (Matrix Factorization)", short: "SVD", precision_at_10: 0.758, recall_at_10: 0.704, f1_score: 0.730, rmse: 0.918, mae: 0.721 },
    { model: "content", label: "Content-Based", short: "Content-Based", precision_at_10: 0.681, recall_at_10: 0.633, f1_score: 0.656, rmse: 1.012, mae: 0.805 },
    { model: "popularity", label: "Popularity-Based", short: "Popularity-Based", precision_at_10: 0.623, recall_at_10: 0.571, f1_score: 0.596, rmse: 1.045, mae: 0.832 },
  ],
};

const delay = (ms = 100) => new Promise((resolve) => setTimeout(resolve, ms));

// ---------------- HTTP helper ----------------
async function request(path, options = {}) {
  const res = await fetch(`${API_URL}${path}`, {
    headers: { "Content-Type": "application/json", ...options.headers },
    ...options,
  });

  const isJson = res.headers.get("content-type")?.includes("application/json");
  const data = isJson ? await res.json() : null;

  if (!res.ok) {
    const message = data?.detail || `Lỗi HTTP ${res.status}`;
    throw new Error(message);
  }
  return data;
}

// ---------------- API functions theo contract TV3 ----------------

export async function getHealth() {
  if (USE_MOCK) {
    await delay(50);
    return { status: "ok", mode: "mock" };
  }
  return request("/health");
}

export async function getMovies({
  page = 1,
  pageSize = 24,
  search = "",
  genre = "",
  year = "",
  minRating = 0,
  sort = "popular",
} = {}) {
  if (USE_MOCK) {
    await delay();
    const q = search.trim().toLowerCase();
    let filtered = MOCK_MOVIES.filter((m) => {
      const matchSearch = !q || m.title.toLowerCase().includes(q);
      const matchGenre = !genre || m.genres.includes(genre);
      const matchRating = !minRating || (m.rating || 0) >= Number(minRating);
      let matchYear = true;
      if (year === "2020+") matchYear = (m.year || 0) >= 2020;
      else if (year === "2010-2019") matchYear = (m.year || 0) >= 2010 && (m.year || 0) <= 2019;
      else if (year === "2000-2009") matchYear = (m.year || 0) >= 2000 && (m.year || 0) <= 2009;
      else if (year === "<2000") matchYear = (m.year || 0) < 2000;
      return matchSearch && matchGenre && matchRating && matchYear;
    });

    if (sort === "rating") {
      filtered = [...filtered].sort((a, b) => (b.rating || 0) - (a.rating || 0));
    } else if (sort === "newest") {
      filtered = [...filtered].sort((a, b) => (b.year || 0) - (a.year || 0));
    } else if (sort === "title") {
      filtered = [...filtered].sort((a, b) => a.title.localeCompare(b.title));
    }

    const start = (page - 1) * pageSize;
    return {
      items: filtered.slice(start, start + pageSize),
      total: filtered.length,
      page,
      page_size: pageSize,
    };
  }
  const params = new URLSearchParams({
    page: String(page),
    page_size: String(pageSize),
    search,
    genre,
  });
  return request(`/movies?${params.toString()}`);
}

export async function getMovie(id) {
  if (USE_MOCK) {
    await delay();
    const movie = MOCK_MOVIES.find((m) => m.movie_id === Number(id));
    if (!movie) throw new Error(`Không tìm thấy phim #${id}`);
    return movie;
  }
  return request(`/movies/${id}`);
}

export async function getUsers(limit = 100, offset = 0) {
  if (USE_MOCK) {
    await delay(60);
    return mockUsers.slice(offset, offset + limit);
  }
  return request(`/users?limit=${limit}&offset=${offset}`);
}

export async function createUser() {
  if (USE_MOCK) {
    await delay();
    const maxId = mockUsers.reduce((max, u) => Math.max(max, u.user_id), 943);
    const nextId = maxId + 1;
    const newUser = { user_id: nextId, name: `User #${nextId}`, source: "web", n_ratings: 0 };
    mockUsers.push(newUser);
    mockRatings[nextId] = [];
    return newUser;
  }
  return request("/users", { method: "POST" });
}

export async function getUserRatings(userId) {
  if (USE_MOCK) {
    await delay(60);
    const list = mockRatings[Number(userId)] || [];
    return list.map((r) => {
      const movie = MOCK_MOVIES.find((m) => m.movie_id === r.movie_id);
      return { ...r, movie };
    });
  }
  return request(`/users/${userId}/ratings`);
}

export async function postRating(userId, movieId, rating) {
  if (USE_MOCK) {
    await delay();
    const uid = Number(userId);
    const mid = Number(movieId);
    const r = Number(rating);
    if (!Number.isInteger(r) || r < 1 || r > 5) {
      throw new Error("Rating phải là số nguyên từ 1 đến 5");
    }
    const list = (mockRatings[uid] = mockRatings[uid] || []);
    const existing = list.find((item) => item.movie_id === mid);
    const entry = { user_id: uid, movie_id: mid, rating: r, timestamp: Math.floor(Date.now() / 1000) };
    if (existing) {
      Object.assign(existing, entry);
    } else {
      list.push(entry);
      const user = mockUsers.find((u) => u.user_id === uid);
      if (user) user.n_ratings = list.length;
    }
    return entry;
  }
  return request("/ratings", {
    method: "POST",
    body: JSON.stringify({ user_id: Number(userId), movie_id: Number(movieId), rating: Number(rating) }),
  });
}

export async function getRecommendations(userId, model = "cf", topK = 10) {
  if (USE_MOCK) {
    await delay();
    const uid = Number(userId);
    const userRatings = mockRatings[uid] || [];
    const ratedIds = new Set(userRatings.map((r) => r.movie_id));
    const isColdStart = userRatings.length === 0 && model !== "popularity";
    const effectiveModel = isColdStart ? "popularity" : model;

    let candidates = MOCK_MOVIES.filter((m) => !ratedIds.has(m.movie_id));
    if (effectiveModel === "svd") {
      candidates = [...candidates].sort((a, b) => (b.rating || 0) - (a.rating || 0));
    } else if (effectiveModel === "content") {
      candidates = [...candidates].reverse();
    }

    const items = candidates.slice(0, topK).map((m, idx) => ({
      ...m,
      score: Number((m.rating || 4.8 - idx * 0.1).toFixed(1)),
    }));

    return {
      user_id: uid,
      model: effectiveModel,
      requested_model: model,
      fallback: isColdStart,
      items,
    };
  }
  const params = new URLSearchParams({ model, top_k: String(topK) });
  return request(`/recommendations/${userId}?${params.toString()}`);
}

export async function getModelMetrics() {
  if (USE_MOCK) {
    await delay();
    return MOCK_METRICS;
  }
  return request("/models/metrics");
}
