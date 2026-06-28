import React from 'react';
import { MessageCircle } from 'lucide-react';

const StatCard = ({ label, value, delta }) => (
  <div className="bg-white dark:bg-slate-800 rounded-xl p-5 border border-slate-100 dark:border-slate-700 shadow-sm">
    <div className="flex items-center justify-between mb-3">
      <p className="text-xs font-medium text-slate-500 uppercase tracking-wide">{label}</p>
      <div className="bg-purple-50 dark:bg-purple-900/30 p-2 rounded-lg">
        <MessageCircle size={18} className="text-purple-600 dark:text-purple-400" />
      </div>
    </div>
    <p className="text-2xl font-bold text-slate-900 dark:text-white">{value}</p>
    {delta && <p className="text-xs text-purple-600 mt-1">{delta}</p>}
  </div>
);

export default StatCard;