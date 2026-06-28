import React from 'react';
import API from '../api.js';
import ContentCard from '../components/ContentCard.jsx';
import LoadingSkeleton from '../components/LoadingSkeleton.jsx';
import Toast from '../components/Toast.jsx';
import { Search } from 'lucide-react';

const CatalogPage = () => {
  const [contents, setContents] = React.useState([]);
  const [search, setSearch] = React.useState('');
  const [loading, setLoading] = React.useState(true);
  const [toast, setToast] = React.useState(null);

  const initialData = [
    { id: 1, title: 'The Great Adventure', release_year: 2022, thumbnail_url: 'https://via.placeholder.com/300x170', description: 'An epic journey.' },
    { id: 2, title: 'Mystery Manor', release_year: 2021, thumbnail_url: 'https://via.placeholder.com/300x170', description: 'A whodunit.' },
    { id: 3, title: 'Space Odyssey', release_year: 2023, thumbnail_url: 'https://via.placeholder.com/300x170', description: 'Sci‑fi thrills.' },
    { id: 4, title: 'Comedy Nights', release_year: 2020, thumbnail_url: 'https://via.placeholder.com/300x170', description: 'Laugh out loud.' },
    { id: 5, title: 'Romantic Tales', release_year: 2019, thumbnail_url: 'https://via.placeholder.com/300x170', description: 'Love stories.' }
  ];

  React.useEffect(() => {
    const fetchContents = async () => {
      try {
        const res = await API.get('/contents');
        setContents(res.data.items || initialData);
      } catch (err) {
        setToast({ msg: 'Failed to load catalog.', type: 'error' });
        setContents(initialData);
      }
      setLoading(false);
    };
    fetchContents();
  }, []);

  const filtered = contents.filter(c => c.title.toLowerCase().includes(search.toLowerCase()));

  return (
    <div>
      <div className="flex justify-between items-center mb-4">
        <h2 className="text-2xl font-semibold text-slate-900 dark:text-white">Catalog</h2>
        <div className="relative">
          <input type="text" value={search} onChange={e => setSearch(e.target.value)} placeholder="Search titles..." className="input pl-10" />
          <Search size={16} className="absolute left-3 top-1/2 transform -translate-y-1/2 text-slate-400" />
        </div>
      </div>
      {loading ? (
        <LoadingSkeleton rows={5} />
      ) : filtered.length === 0 ? (
        <div className="text-center py-10">
          <MessageCircle size={48} className="mx-auto text-slate-400" />
          <p className="mt-4 text-slate-500 dark:text-slate-400">No results found.</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {filtered.map(content => (
            <ContentCard key={content.id} content={content} />
          ))}
        </div>
      )}
      {toast && <Toast toast={toast} />}
    </div>
  );
};

export default CatalogPage;