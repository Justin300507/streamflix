import React from 'react';
import { useLocation } from 'react-router-dom';
import API from '../api.js';
import ContentCard from '../components/ContentCard.jsx';
import LoadingSkeleton from '../components/LoadingSkeleton.jsx';
import Toast from '../components/Toast.jsx';
import { Search } from 'lucide-react';

const useQuery = () => new URLSearchParams(useLocation().search);

const SearchResultsPage = () => {
  const query = useQuery();
  const q = query.get('q') || '';
  const [results, setResults] = React.useState([]);
  const [loading, setLoading] = React.useState(true);
  const [toast, setToast] = React.useState(null);

  React.useEffect(() => {
    const fetchResults = async () => {
      try {
        const res = await API.get('/search', { params: { q } });
        setResults(res.data.items || []);
      } catch (err) {
        setToast({ msg: 'Search failed.', type: 'error' });
      }
      setLoading(false);
    };
    fetchResults();
  }, [q]);

  return (
    <div>
      <h2 className="text-2xl font-semibold text-slate-900 dark:text-white mb-4">Search results for "{q}"</h2>
      {loading ? (
        <LoadingSkeleton rows={5} />
      ) : results.length === 0 ? (
        <div className="text-center py-10">
          <Search size={48} className="mx-auto text-slate-400" />
          <p className="mt-4 text-slate-500 dark:text-slate-400">No results found.</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {results.map(item => (
            <ContentCard key={item.id} content={item} />
          ))}
        </div>
      )}
      {toast && <Toast toast={toast} />}
    </div>
  );
};

export default SearchResultsPage;