import React from 'react';
import API from '../api.js';
import WatchlistItem from '../components/WatchlistItem.jsx';
import LoadingSkeleton from '../components/LoadingSkeleton.jsx';
import Toast from '../components/Toast.jsx';

const WatchlistPage = () => {
  const [items, setItems] = React.useState([]);
  const [loading, setLoading] = React.useState(true);
  const [toast, setToast] = React.useState(null);

  React.useEffect(() => {
    const fetchWatchlist = async () => {
      try {
        const res = await API.get('/watchlist');
        setItems(res.data.items || []);
      } catch (err) {
        setToast({ msg: 'Failed to load watchlist.', type: 'error' });
      }
      setLoading(false);
    };
    fetchWatchlist();
  }, []);

  const handleRemove = async id => {
    try {
      await API.delete(`/watchlist/${id}`);
      setItems(prev => prev.filter(i => i.id !== id));
      setToast({ msg: 'Removed from watchlist.', type: 'success' });
    } catch (err) {
      setToast({ msg: 'Failed to remove item.', type: 'error' });
    }
  };

  return (
    <div>
      <h2 className="text-2xl font-semibold text-slate-900 dark:text-white mb-4">Your Watchlist</h2>
      {loading ? (
        <LoadingSkeleton rows={5} />
      ) : items.length === 0 ? (
        <p className="text-slate-500 dark:text-slate-400">Your watchlist is empty.</p>
      ) : (
        <div className="space-y-3">
          {items.map(item => (
            <WatchlistItem key={item.id} item={item} onRemove={handleRemove} />
          ))}
        </div>
      )}
      {toast && <Toast toast={toast} />}
    </div>
  );
};

export default WatchlistPage;