import React from 'react';
import { X } from 'lucide-react';

const WatchlistItem = ({ item, onRemove }) => (
  <div className="bg-white dark:bg-slate-800 rounded-xl border border-slate-100 dark:border-slate-700 p-4 flex items-center justify-between hover:shadow-sm transition-shadow">
    <div className="flex items-center gap-3">
      <img src={item.thumbnail_url} alt={item.title} className="w-12 h-12 rounded-md object-cover" />
      <div>
        <p className="text-sm font-semibold text-slate-900 dark:text-white">{item.title}</p>
        <p className="text-xs text-slate-500 dark:text-slate-400">{item.release_year}</p>
      </div>
    </div>
    <button onClick={() => onRemove(item.id)} className="p-2 text-slate-400 hover:text-red-600">
      <X size={16} />
    </button>
  </div>
);

export default WatchlistItem;