import React from 'react';
import { useParams } from 'react-router-dom';
import API from '../api.js';
import LoadingSkeleton from '../components/LoadingSkeleton.jsx';
import RatingStars from '../components/RatingStars.jsx';
import Toast from '../components/Toast.jsx';

const ContentDetailPage = () => {
  const { id } = useParams();
  const [content, setContent] = React.useState(null);
  const [loading, setLoading] = React.useState(true);
  const [rating, setRating] = React.useState(0);
  const [toast, setToast] = React.useState(null);

  React.useEffect(() => {
    const fetchContent = async () => {
      try {
        const res = await API.get(`/contents/${id}`);
        setContent(res.data);
      } catch (err) {
        setToast({ msg: 'Failed to load content.', type: 'error' });
      }
      setLoading(false);
    };
    fetchContent();
  }, [id]);

  const handleRate = async score => {
    setRating(score);
    try {
      await API.post('/ratings', { profile_id: 1, content_id: id, score });
      setToast({ msg: 'Rating saved!', type: 'success' });
    } catch (err) {
      setToast({ msg: 'Failed to save rating.', type: 'error' });
    }
  };

  if (loading) return <LoadingSkeleton rows={3} />;
  if (!content) return <p className="text-slate-500 dark:text-slate-400">Content not found.</p>;

  return (
    <div>
      <h2 className="text-3xl font-bold text-slate-900 dark:text-white mb-4">{content.title}</h2>
      <div className="mb-6">
        <video src={content.video_url} controls className="w-full max-h-96 rounded-lg" />
      </div>
      <p className="text-slate-700 dark:text-slate-300 mb-4">{content.description}</p>
      <div className="flex items-center gap-4">
        <RatingStars score={rating} onRate={handleRate} />
        <span className="text-sm text-slate-500 dark:text-slate-400">Your rating</span>
      </div>
      {toast && <Toast toast={toast} />}
    </div>
  );
};

export default ContentDetailPage;