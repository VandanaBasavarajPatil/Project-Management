// src/components/Common/NotificationBell.js - Notification Bell Icon Component

import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import '../Common/Common.css';

const NotificationBell = ({ unreadCount = 0 }) => {
  const [showDropdown, setShowDropdown] = useState(false);
  const [notifications, setNotifications] = useState([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (showDropdown) {
      fetchNotifications();
    }
  }, [showDropdown]);

  const fetchNotifications = async () => {
    try {
      setLoading(true);
      // In a real app, fetch from API
      setNotifications([
        {
          id: 1,
          title: 'Issue Updated',
          message: 'Issue #42 has been updated',
          timestamp: '2 minutes ago',
          read: false,
        },
        {
          id: 2,
          title: 'New Comment',
          message: 'Someone commented on your issue',
          timestamp: '1 hour ago',
          read: false,
        },
      ]);
    } catch (err) {
      console.error('Error fetching notifications:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="notification-bell-container">
      <button
        className="notification-bell"
        onClick={() => setShowDropdown(!showDropdown)}
        aria-label="Notifications"
      >
        🔔
        {unreadCount > 0 && (
          <span className="notification-badge">{unreadCount > 9 ? '9+' : unreadCount}</span>
        )}
      </button>

      {showDropdown && (
        <div className="notification-dropdown">
          <div className="dropdown-header">
            <h3>Notifications</h3>
            <button
              onClick={() => setShowDropdown(false)}
              className="close-btn"
              aria-label="Close"
            >
              ✕
            </button>
          </div>

          {loading ? (
            <div className="dropdown-loading">
              <p>Loading...</p>
            </div>
          ) : notifications.length === 0 ? (
            <div className="dropdown-empty">
              <p>No new notifications</p>
            </div>
          ) : (
            <>
              <div className="dropdown-list">
                {notifications.map(notification => (
                  <div
                    key={notification.id}
                    className={`dropdown-item ${notification.read ? 'read' : 'unread'}`}
                  >
                    <div className="item-content">
                      <p className="item-title">{notification.title}</p>
                      <p className="item-message">{notification.message}</p>
                      <span className="item-time">{notification.timestamp}</span>
                    </div>
                  </div>
                ))}
              </div>
              <Link to="/notifications" className="dropdown-footer">
                View All Notifications →
              </Link>
            </>
          )}
        </div>
      )}
    </div>
  );
};

export default NotificationBell;