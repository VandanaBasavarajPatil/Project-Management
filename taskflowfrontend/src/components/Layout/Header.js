// src/components/Layout/Header.js - Navigation Header Component

import React, { useState } from 'react';
import { Link, useNavigate, useLocation } from 'react-router-dom';
import { useAuth } from '../../hooks/useAuth';
import './Layout.css';

const Header = () => {
  const navigate = useNavigate();
  const location = useLocation();
  const { user, logout } = useAuth();
  const [showUserMenu, setShowUserMenu] = useState(false);
  const [showMobileMenu, setShowMobileMenu] = useState(false);

  const handleLogout = async () => {
    await logout();
    navigate('/login');
  };

  const isActive = (path) => {
    return location.pathname === path || location.pathname.startsWith(path + '/');
  };

  const navItems = [
    { path: '/dashboard', label: 'Dashboard', icon: '📊' },
    { path: '/projects', label: 'Projects', icon: '📁' },
    { path: '/issues', label: 'Issues', icon: '📋' },
    { path: '/sprints', label: 'Sprints', icon: '🏃' },
    { path: '/board', label: 'Board', icon: '📌' },
    { path: '/analytics', label: 'Analytics', icon: '📈' },
  ];

  return (
    <header className="header">
      <div className="header-container">
        {/* Logo */}
        <div className="header-logo">
          <Link to="/dashboard" className="logo-link">
            <span className="logo-icon">⚡</span>
            <span className="logo-text">TaskFlow</span>
          </Link>
        </div>

        {/* Navigation - Desktop */}
        <nav className="header-nav desktop-nav">
          {navItems.map(item => (
            <Link
              key={item.path}
              to={item.path}
              className={`nav-item ${isActive(item.path) ? 'active' : ''}`}
              title={item.label}
            >
              <span className="nav-icon">{item.icon}</span>
              <span className="nav-label">{item.label}</span>
            </Link>
          ))}
        </nav>

        {/* Right Side - Desktop */}
        <div className="header-right desktop-nav">
          {/* Notifications */}
          <Link to="/notifications" className="header-icon" title="Notifications">
            <span className="icon-text">🔔</span>
            <span className="notification-badge">3</span>
          </Link>

          {/* User Menu */}
          <div className="user-menu">
            <button
              className="user-button"
              onClick={() => setShowUserMenu(!showUserMenu)}
              title="User Menu"
            >
              <div className="user-avatar">
                {user?.name?.charAt(0).toUpperCase() || 'U'}
              </div>
              <span className="user-name">{user?.name || 'User'}</span>
            </button>

            {showUserMenu && (
              <div className="user-dropdown">
                <Link to="/profile" className="dropdown-item">
                  👤 Profile
                </Link>
                <Link to="/settings" className="dropdown-item">
                  ⚙️ Settings
                </Link>
                <div className="dropdown-divider"></div>
                <button
                  onClick={handleLogout}
                  className="dropdown-item logout"
                >
                  🚪 Logout
                </button>
              </div>
            )}
          </div>
        </div>

        {/* Mobile Menu Button */}
        <button
          className="mobile-menu-btn"
          onClick={() => setShowMobileMenu(!showMobileMenu)}
        >
          <span></span>
          <span></span>
          <span></span>
        </button>

        {/* Mobile Menu */}
        {showMobileMenu && (
          <nav className="header-nav mobile-nav">
            {navItems.map(item => (
              <Link
                key={item.path}
                to={item.path}
                className={`nav-item ${isActive(item.path) ? 'active' : ''}`}
                onClick={() => setShowMobileMenu(false)}
              >
                <span className="nav-icon">{item.icon}</span>
                <span className="nav-label">{item.label}</span>
              </Link>
            ))}
            <div className="mobile-nav-divider"></div>
            <Link to="/notifications" className="nav-item">
              <span className="nav-icon">🔔</span>
              <span className="nav-label">Notifications</span>
            </Link>
            <Link to="/profile" className="nav-item">
              <span className="nav-icon">👤</span>
              <span className="nav-label">Profile</span>
            </Link>
            <Link to="/settings" className="nav-item">
              <span className="nav-icon">⚙️</span>
              <span className="nav-label">Settings</span>
            </Link>
            <button onClick={handleLogout} className="nav-item logout">
              <span className="nav-icon">🚪</span>
              <span className="nav-label">Logout</span>
            </button>
          </nav>
        )}
      </div>
    </header>
  );
};

export default Header;