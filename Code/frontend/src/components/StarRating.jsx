// Chấm sao 1–5 (số nguyên), props: value, onRate, disabled
import { useState } from "react";

export default function StarRating({ value = 0, onRate, disabled = false }) {
  const [hovered, setHovered] = useState(0);
  const displayValue = hovered || value;

  return (
    <div className="star-rating" role="group" aria-label="Đánh giá sao">
      {[1, 2, 3, 4, 5].map((star) => {
        const active = star <= displayValue;
        return (
          <button
            key={star}
            type="button"
            className={`star-btn ${active ? "active" : ""}`}
            disabled={disabled}
            onMouseEnter={() => !disabled && setHovered(star)}
            onMouseLeave={() => setHovered(0)}
            onClick={() => onRate && onRate(star)}
            title={`${star} sao`}
          >
            ★
          </button>
        );
      })}
      <span className="star-label">
        {value > 0 ? `${value}/5 sao` : "Chưa đánh giá"}
      </span>
    </div>
  );
}
