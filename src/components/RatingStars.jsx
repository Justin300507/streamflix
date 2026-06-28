import React from 'react';
import { ThumbsUp } from 'lucide-react';

const RatingStars = ({ score, onRate }) => {
  const stars = [1, 2, 3, 4, 5];
  return (
    <div className="flex items-center gap-1">
      {stars.map(star => (
        <button key={star} onClick={() => onRate(star)} className="p-0.5">
          <ThumbsUp size={16} className={star <= score ? 'text-purple-600' : 'text-slate-300'} />
        </button>
      ))}
    </div>
  );
};

export default RatingStars;