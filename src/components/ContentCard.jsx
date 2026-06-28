import React from 'react';
import { Link } from 'react-router-dom';
import { Heart } from 'lucide-react';

const ContentCard = ({ content }) => (
  <div className="bg-white dark:bg-slate-800 rounded-xl border border-slate-100 dark:border-slate-700 p-4 flex flex-col hover:shadow-sm transition-shadow">
    <Link to={`/content/${content.id}`} className="flex-1">
      <img src={content.thumbnail_url} alt={content.title} className="w-full h-48 object-cover rounded-md mb-3" />
      <h3 className="text-lg font-semibold text-slate-900 dark:text-white">{content.title}</h3>
      <p className="text-sm text-slate-500 dark:text-slate-400">{content.release_year}</p>
    </Link>
    <button className="mt-2 flex items-center gap-1 text-purple-600 hover:text-purple-800">
      <Heart size={16} /> Add to Watchlist
    </button>
  </div>
);

export default ContentCard;