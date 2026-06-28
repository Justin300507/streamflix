import React from 'react';
import API from '../api.js';
import StatCard from '../components/StatCard.jsx';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import LoadingSkeleton from '../components/LoadingSkeleton.jsx';
import Toast from '../components/Toast.jsx';

const DashboardPage = () => {
  const [stats, setStats] = React.useState([]);
  const [chartData, setChartData] = React.useState([]);
  const [recent, setRecent] = React.useState([]);
  const [loading, setLoading] = React.useState(true);
  const [toast, setToast] = React.useState(null);

  React.useEffect(() => {
    const fetchData = async () => {
      try {
        const res = await API.get('/stats/summary');
        setStats(res.data.stats || []);
        setChartData(res.data.chart || []);
        setRecent(res.data.recent || []);
      } catch (err) {
        setToast({ msg: 'Failed to load dashboard.', type: 'error' });
      }
      setLoading(false);
    };
    fetchData();
  }, []);

  return (
    <div>
      <h2 className="text-2xl font-semibold text-slate-900 dark:text-white mb-6">Dashboard</h2>
      {loading ? (
        <LoadingSkeleton rows={4} />
      ) : (
        <>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
            {stats.map((s, i) => (
              <StatCard key={i} label={s.label} value={s.value} delta={s.delta} />
            ))}
          </div>
          <div className="bg-white dark:bg-slate-800 rounded-xl border border-slate-100 dark:border-slate-700 p-5 mb-6">
            <h3 className="font-semibold text-slate-900 dark:text-white mb-4">Monthly Overview</h3>
            <ResponsiveContainer width="100%" height={240}>
              <AreaChart data={chartData}>
                <defs>
                  <linearGradient id="colorTotal" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#a855f7" stopOpacity={0.15} />
                    <stop offset="95%" stopColor="#a855f7" stopOpacity={0} />
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="month" tick={{ fontSize: 12, fill: '#94a3b8' }} axisLine={false} tickLine={false} />
                <YAxis tick={{ fontSize: 12, fill: '#94a3b8' }} axisLine={false} tickLine={false} />
                <Tooltip contentStyle={{ background: '#1e293b', border: 'none', borderRadius: '8px', color: '#f1f5f9' }} />
                <Area type="monotone" dataKey="total" stroke="#a855f7" strokeWidth={2} fill="url(#colorTotal)" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
          <div className="bg-white dark:bg-slate-800 rounded-xl border border-slate-100 dark:border-slate-700 p-5">
            <h3 className="font-semibold text-slate-900 dark:text-white mb-4">Recent Activity</h3>
            {recent.length === 0 ? (
              <p className="text-slate-500 dark:text-slate-400">No recent activity.</p>
            ) : (
              <ul className="space-y-3">
                {recent.map(item => (
                  <li key={item.id} className="text-slate-900 dark:text-white">{item.message}</li>
                ))}
              </ul>
            )}
          </div>
        </>
      )}
      {toast && <Toast toast={toast} />}
    </div>
  );
};

export default DashboardPage;