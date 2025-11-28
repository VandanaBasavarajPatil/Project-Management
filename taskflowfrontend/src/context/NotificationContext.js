// src/context/NotificationContext.js - Notifications Management Context

import React, { createContext, useState, useCallback, useEffect } from 'react';
import notificationsAPI from '../api/notifications';

export const NotificationContext = createContext();

export const NotificationProvider = ({ children }) => {
  const [notifications, setNotifications] = useState([]);
  const [unreadCount, setUnreadCount] = useState(0);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Fetch notifications on mount
  useEffect(() => {
    fetchNotifications();
  }, []);

  const fetchNotifications = useCallback(async (params = {}) => {
    try {
      setLoading(true);
      setError(null);
      const response = await notificationsAPI.getAll(params);
      const notifList = response.results || response;
      setNotifications(notifList);

      // Calculate unread count
      const unread = notifList.filter((n) => !n.is_read).length;
      setUnreadCount(unread);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }, []);

  const markAsRead = useCallback(
    async (notificationId) => {
      try {
        await notificationsAPI.markAsRead(notificationId);
        setNotifications(
          notifications.map((n) =>
            n.id === notificationId ? { ...n, is_read: true } : n
          )
        );
        setUnreadCount(Math.max(0, unreadCount - 1));
      } catch (err) {
        setError(err.message);
      }
    },
    [notifications, unreadCount]
  );

  const markAllAsRead = useCallback(async () => {
    try {
      await notificationsAPI.markAllAsRead();
      setNotifications(notifications.map((n) => ({ ...n, is_read: true })));
      setUnreadCount(0);
    } catch (err) {
      setError(err.message);
    }
  }, [notifications]);

  const deleteNotification = useCallback(
    async (notificationId) => {
      try {
        await notificationsAPI.delete(notificationId);
        setNotifications(
          notifications.filter((n) => n.id !== notificationId)
        );
      } catch (err) {
        setError(err.message);
      }
    },
    [notifications]
  );

  const addNotification = useCallback((notification) => {
    setNotifications([notification, ...notifications]);
    if (!notification.is_read) {
      setUnreadCount(unreadCount + 1);
    }
  }, [notifications, unreadCount]);

  const value = {
    notifications,
    unreadCount,
    loading,
    error,
    fetchNotifications,
    markAsRead,
    markAllAsRead,
    deleteNotification,
    addNotification,
  };

  return (
    <NotificationContext.Provider value={value}>
      {children}
    </NotificationContext.Provider>
  );
};

export default NotificationContext;