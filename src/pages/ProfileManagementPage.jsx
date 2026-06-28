import React from 'react';
import API from '../api.js';
import LoadingSkeleton from '../components/LoadingSkeleton.jsx';
import Toast from '../components/Toast.jsx';
import { Plus } from 'lucide-react';

const ProfileManagementPage = () => {
  const [profiles, setProfiles] = React.useState([]);
  const [loading, setLoading] = React.useState(true);
  const [showForm, setShowForm] = React.useState(false);
  const [name, setName] = React.useState('');
  const [maturity, setMaturity] = React.useState('');
  const [submitting, setSubmitting] = React.useState(false);
  const [toast, setToast] = React.useState(null);

  React.useEffect(() => {
    const fetchProfiles = async () => {
      try {
        const res = await API.get('/profiles');
        setProfiles(res.data.items || []);
      } catch (err) {
        setToast({ msg: 'Failed to load profiles.', type: 'error' });
      }
      setLoading(false);
    };
    fetchProfiles();
  }, []);

  const handleAdd = async e => {
    e.preventDefault();
    setSubmitting(true);
    try {
      const res = await API.post('/profiles', { name, maturity_level: maturity });
      setProfiles(prev => [...prev, res.data]);
      setToast({ msg: 'Profile created.', type: 'success' });
      setShowForm(false);
      setName('');
      setMaturity('');
    } catch (err) {
      setToast({ msg: 'Failed to create profile.', type: 'error' });
    }
    setSubmitting(false);
  };

  return (
    <div>
      <div className="flex justify-between items-center mb-4">
        <h2 className="text-2xl font-semibold text-slate-900 dark:text-white">Profiles</h2>
        <button onClick={() => setShowForm(true)} className="btn-primary flex items-center gap-1.5">
          <Plus size={16} /> Add Profile
        </button>
      </div>
      {loading ? (
        <LoadingSkeleton rows={3} />
      ) : profiles.length === 0 ? (
        <p className="text-slate-500 dark:text-slate-400">No profiles found.</p>
      ) : (
        <ul className="space-y-2">
          {profiles.map(p => (
            <li key={p.id} className="bg-white dark:bg-slate-800 rounded-xl p-4 border border-slate-100 dark:border-slate-700">
              <p className="font-medium text-slate-900 dark:text-white">{p.name}</p>
              <p className="text-sm text-slate-500 dark:text-slate-400">Maturity: {p.maturity_level || 'None'}</p>
            </li>
          ))}
        </ul>
      )}
      {showForm && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center">
          <form className="bg-white dark:bg-slate-800 rounded-xl p-6 w-full max-w-sm" onSubmit={handleAdd}>
            <h3 className="text-lg font-semibold mb-4 text-slate-900 dark:text-white">New Profile</h3>
            <div className="space-y-2 mb-4">
              <label className="text-xs font-medium text-slate-700 dark:text-slate-300">Name</label>
              <input type="text" value={name} onChange={e => setName(e.target.value)} placeholder="e.g. Alex Chen" className="input" required />
            </div>
            <div className="space-y-2 mb-4">
              <label className="text-xs font-medium text-slate-700 dark:text-slate-300">Maturity Level</label>
              <input type="text" value={maturity} onChange={e => setMaturity(e.target.value)} placeholder="e.g. PG-13" className="input" />
            </div>
            <div className="flex justify-end gap-2">
              <button type="button" onClick={() => setShowForm(false)} className="btn-primary bg-slate-300 hover:bg-slate-400 text-slate-800">Cancel</button>
              <button type="submit" disabled={submitting || !name} className="btn-primary">
                {submitting ? 'Saving...' : 'Create'}
              </button>
            </div>
          </form>
        </div>
      )}
      {toast && <Toast toast={toast} />}
    </div>
  );
};

export default ProfileManagementPage;