import React from 'react';
import { NavLink } from 'react-router-dom';
import { MessageCircle, Users, Heart, Bell, AtSign, Send, ThumbsUp, Share2 } from 'lucide-react';

const Sidebar = () => (
  <aside className="w-56 bg-purple-950 text-purple-100 flex flex-col px-3 py-4 fixed h-full">
    <div className="flex items-center gap-2 px-2 mb-6">
      <div className="w-7 h-7 rounded-lg bg-gradient-to-br from-purple-500 to-pink-500 flex items-center justify-center">
        <span className="text-white text-sm font-bold">A</span>
      </div>
      <span className="font-bold text-white text-sm">Streamify</span>
    </div>
    <nav className="flex-1 space-y-0.5">
      <NavLink to="/dashboard" className={({ isActive }) => `flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${isActive ? 'bg-purple-800 text-white' : 'text-purple-300 hover:bg-purple-900 hover:text-white'}`}>
        <MessageCircle size={16} className="text-purple-300" /> Dashboard
      </NavLink>
      <NavLink to="/catalog" className={({ isActive }) => `flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${isActive ? 'bg-purple-800 text-white' : 'text-purple-300 hover:bg-purple-900 hover:text-white'}`}>
        <AtSign size={16} className="text-purple-300" /> Catalog
      </NavLink>
      <NavLink to="/watchlist" className={({ isActive }) => `flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${isActive ? 'bg-purple-800 text-white' : 'text-purple-300 hover:bg-purple-900 hover:text-white'}`}>
        <Heart size={16} className="text-purple-300" /> Watchlist
      </NavLink>
      <NavLink to="/profiles" className={({ isActive }) => `flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${isActive ? 'bg-purple-800 text-white' : 'text-purple-300 hover:bg-purple-900 hover:text-white'}`}>
        <Users size={16} className="text-purple-300" /> Profiles
      </NavLink>
      <NavLink to="/admin" className={({ isActive }) => `flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${isActive ? 'bg-purple-800 text-white' : 'text-purple-300 hover:bg-purple-900 hover:text-white'}`}>
        <Bell size={16} className="text-purple-300" /> Admin
      </NavLink>
    </nav>
  </aside>
);

export default Sidebar;