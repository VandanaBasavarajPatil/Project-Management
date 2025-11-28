// src/pages/NotificationsPage.js - Notifications Center Page

import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import apiClient from '../api/client';
import '../components/Notifications/Notifications.css';

// Notification Item Component
const NotificationItem = ({ notification, onRead, onDelete }) => {
  const handleMarkAsRead = async () => {
    try {
      await apiClient.post(`/notifications/${notification.id}/read/`);
      onRead(notification.id);
    } catch (err) {
      console.error('Error marking notification as read:', err);
    }
  };

  const handleDelete = async () => {
    try {
      await apiClient.delete(`/notifications/${notification.id}/`);
      onDelete(notification.id);
    } catch (err) {
      console.error('Error deleting notification:', err);
    }
  };

  const getNotificationIcon = (type) => {
    const icons = {
      issue_created: '📋',
      issue_updated: '✏️',
      issue_assigned: '👤',
      comment_added: '💬',
      sprint_started: '🏃',
      sprint_completed: '🏁',
      member_joined: '👥',
      project_updated: '📁',
      default: '🔔',
    };
    return icons[type] || icons.default;
  };

  return (
    <div className={`notification-item ${notification.is_read ? 'read' : 'unread'}`}>
      <div className="notification-icon">
        {getNotificationIcon(notification.type)}
      </div>
      <div className="notification-content">
        <h4 className="notification-title">{notification.title}</h4>
        <p className="notification-message">{notification.message}</p>
        <span className="notification-time">
          {new Date(notification.created_at).toLocaleString()}
        </span>
      </div>
      <div className="notification-actions">
        {!notification.is_read && (
          <button
            onClick={handleMarkAsRead}
            className="action-btn"
            title="Mark as read"
          >
            ✓
          </button>
        )}
        <button
          onClick={handleDelete}
          className="action-btn delete"
          title="Delete"
        >
          ✕
        </button>
      </div>
    </div>
  );
};

// Notification Filters Component
const NotificationFilters = ({ onFilterChange, filters }) => {
  const notificationTypes = [
    'All',
    'Issue',
    'Sprint',
    'Comment',
    'Team',
    'Project',
  ];

  return (
    <div className="notification-filters">
      {notificationTypes.map(type => (
        <button
          key={type}
          className={`filter-btn ${filters.type === type ? 'active' : ''}`}
          onClick={() => onFilterChange({ ...filters, type })}
        >
          {type}
        </button>
      ))}
    </div>
  );
};

// Main Notifications Page Component
const NotificationsPage = () => {
  const [notifications, setNotifications] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [filters, setFilters] = useState({ type: 'All', status: 'all' });

  useEffect(() => {
    fetchNotifications();
  }, [filters]);

  const fetchNotifications = async () => {
    try {
      setLoading(true);
      setError(null);

      const params = {};
      if (filters.status !== 'all') {
        params.is_read = filters.status === 'read';
      }

      const response = await apiClient.get('/notifications/', { params });
      setNotifications(response.data.results || response.data);
    } catch (err) {
      console.error('Error fetching notifications:', err);
      setError('Failed to load notifications');
    } finally {
      setLoading(false);
    }
  };

  const handleMarkAsRead = (id) => {
    setNotifications(notifications.map(n =>
      n.id === id ? { ...n, is_read: true } : n
    ));
  };

  const handleDelete = (id) => {
    setNotifications(notifications.filter(n => n.id !== id));
  };

  const handleMarkAllAsRead = async () => {
    try {
      await apiClient.post('/notifications/read-all/');
      setNotifications(notifications.map(n => ({ ...n, is_read: true })));
    } catch (err) {
      console.error('Error marking all as read:', err);
    }
  };

  const unreadCount = notifications.filter(n => !n.is_read).length;

  if (loading) {
    return (
      <div className="notifications-page">
        <div className="loading-state">
          <div className="loading-spinner"></div>
          <p>Loading notifications...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="notifications-page">
      {/* Page Header */}
      <div className="page-header">
        <div className="header-content">
          <h1>Notifications</h1>
          <p>Stay updated with all project activities</p>
        </div>
        {unreadCount > 0 && (
          <button onClick={handleMarkAllAsRead} className="btn btn-secondary">
            Mark all as read ({unreadCount})
          </button>
        )}
      </div>

      {/* Error Message */}
      {error && (
        <div className="error-message">
          <span>⚠️</span>
          <p>{error}</p>
          <button onClick={fetchNotifications} className="link">Retry</button>
        </div>
      )}

      {/* Filters */}
      <NotificationFilters onFilterChange={setFilters} filters={filters} />

      {/* Status Tabs */}
      <div className="status-tabs">
        <button
          className={`tab ${filters.status === 'all' ? 'active' : ''}`}
          onClick={() => setFilters({ ...filters, status: 'all' })}
        >
          All ({notifications.length})
        </button>
        <button
          className={`tab ${filters.status === 'unread' ? 'active' : ''}`}
          onClick={() => setFilters({ ...filters, status: 'unread' })}
        >
          Unread ({unreadCount})
        </button>
        <button
          className={`tab ${filters.status === 'read' ? 'active' : ''}`}
          onClick={() => setFilters({ ...filters, status: 'read' })}
        >
          Read ({notifications.filter(n => n.is_read).length})
        </button>
      </div>

      {/* Notifications List */}
      {notifications.length === 0 ? (
        <div className="empty-state">
          <div className="empty-icon">🔔</div>
          <h3>No notifications</h3>
          <p>You're all caught up! No new notifications to show.</p>
          <Link to="/dashboard" className="btn btn-primary">
            Back to Dashboard
          </Link>
        </div>
      ) : (
        <div className="notifications-list">
          {notifications.map(notification => (
            <NotificationItem
              key={notification.id}
              notification={notification}
              onRead={handleMarkAsRead}
              onDelete={handleDelete}
            />
          ))}
        </div>
      )}

      {/* Preferences Link */}
      <div className="notifications-footer">
        <Link to="/settings" className="link">
          ⚙️ Notification Preferences
        </Link>
      </div>
    </div>
  );
};

export default NotificationsPage;