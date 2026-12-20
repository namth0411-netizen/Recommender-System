// Hiển thị trạng thái loading / error / empty dùng chung
export default function Status({ loading, error, empty, emptyText = "Không có dữ liệu." }) {
  if (loading) {
    return <div className="status-box status-loading">Đang tải dữ liệu...</div>;
  }
  if (error) {
    return <div className="status-box status-error">Lỗi: {error}</div>;
  }
  if (empty) {
    return <div className="status-box status-empty">{emptyText}</div>;
  }
  return null;
}
