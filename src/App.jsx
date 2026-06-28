import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import LoginPage from './pages/LoginPage.jsx';
import SignUpPage from './pages/SignUpPage.jsx';
import DashboardPage from './pages/DashboardPage.jsx';
import CatalogPage from './pages/CatalogPage.jsx';
import ContentDetailPage from './pages/ContentDetailPage.jsx';
import WatchlistPage from './pages/WatchlistPage.jsx';
import ProfileManagementPage from './pages/ProfileManagementPage.jsx';
import AdminDashboardPage from './pages/AdminDashboardPage.jsx';
import SearchResultsPage from './pages/SearchResultsPage.jsx';
import Sidebar from './components/Sidebar.jsx';
import Header from './components/Header.jsx';

const PrivateRoute = ({ children }) => {
  return localStorage.getItem('token') ? children : <Navigate to="/login" replace />;
};

const Layout = ({ children }) => (
  <div className="flex min-h-screen bg-slate-50 dark:bg-slate-900">
    <Sidebar />
    <main className="ml-56 flex-1 p-6 overflow-auto">
      <Header />
      {children}
    </main>
  </div>
);

const App = () => (
  <BrowserRouter>
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route path="/register" element={<SignUpPage />} />
      <Route path="/dashboard" element={<PrivateRoute><Layout><DashboardPage /></Layout></PrivateRoute>} />
      <Route path="/catalog" element={<PrivateRoute><Layout><CatalogPage /></Layout></PrivateRoute>} />
      <Route path="/content/:id" element={<PrivateRoute><Layout><ContentDetailPage /></Layout></PrivateRoute>} />
      <Route path="/watchlist" element={<PrivateRoute><Layout><WatchlistPage /></Layout></PrivateRoute>} />
      <Route path="/profiles" element={<PrivateRoute><Layout><ProfileManagementPage /></Layout></PrivateRoute>} />
      <Route path="/admin" element={<PrivateRoute><Layout><AdminDashboardPage /></Layout></PrivateRoute>} />
      <Route path="/search" element={<PrivateRoute><Layout><SearchResultsPage /></Layout></PrivateRoute>} />
      <Route path="*" element={<Navigate to="/dashboard" replace />} />
    </Routes>
  </BrowserRouter>
);

export default App;