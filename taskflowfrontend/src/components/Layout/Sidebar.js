
frontend_src_components_Layout_Sidebar.js
// src/components/Layout/Sidebar.js - Sidebar Navigation Component

import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import './Layout.css';

const Sidebar = ({ isOpen, onToggle }) => {
  const location = useLocation();

  const isActive = (path) => {
    return location.pathname === path || location.pathname.startsWith(path + '/');
  };

  const menuItems = [
    {
      title: 'Main',
      items: [
        { path: '/dashboard', label: 'Dashboard', icon: '📊' },
      ],
    },
    {
      title: 'Management',
      items: [
        { path: '/projects', label: 'Projects', icon: '📁' },
        { path: '/issues', label: 'Issues', icon: '📋' },
        { path: '/sprints', label: 'Sprints', icon: '🏃' },
        { path: '/board', label: 'Kanban Board', icon: '📌' },
      ],
    },
    {
      title: 'Insights',
      items: [
        { path: '/analytics', label: 'Analytics', icon: '📈' },
        { path: '/notifications', label: 'Notifications', icon: '🔔' },
      ],
    },
    {
      title: 'Settings',
      items: [
        { path: '/profile', label: 'Profile', icon: '👤' },
        { path: '/settings', label: 'Settings', icon: '⚙️' },
      ],
    },
  ];

  return (
    <aside className={`sidebar ${isOpen ? 'open' : 'closed'}`}>
      <div className="sidebar-header">
        <button className="sidebar-toggle" onClick={onToggle} title="Toggle Sidebar">
          {isOpen ? '✕' : '≡'}
        </button>
      </div>

      <nav className="sidebar-nav">
        {menuItems.map((section, idx) => (
          <div key={idx} className="sidebar-section">
            {isOpen && <h4 className="section-title">{section.title}</h4>}
            <ul className="section-items">
              {section.items.map(item => (
                <li key={item.path}>
                  <Link
                    to={item.path}
                    className={`sidebar-link ${isActive(item.path) ? 'active' : ''}`}
                    title={item.label}
                  >
                    <span className="link-icon">{item.icon}</span>
                    {isOpen && <span className="link-label">{item.label}</span>}
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </nav>

      <div className="sidebar-footer">
        <div className="sidebar-info">
          {isOpen && (
            <>
              <p className="info-text">Version 1.0</p>
              <p className="info-text">© 2025 TaskFlow</p>
            </>
          )}
        </div>
      </div>
    </aside>
  );
};

export default Sidebar;