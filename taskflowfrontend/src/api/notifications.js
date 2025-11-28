export const notificationsAPI = {
  // Get all notifications
  getNotifications: (params = {}) => {
    return apiClient.get('/notifications/', { params });
  },

  // Mark notification as read
  markAsRead: (id) => {
    return apiClient.post(`/notifications/${id}/read/`);
  },

  // Mark all as read
  markAllAsRead: () => {
    return apiClient.post('/notifications/read-all/');
  },

  // Delete notification
  deleteNotification: (id) => {
    return apiClient.delete(`/notifications/${id}/`);
  },

  // Get unread count
  getUnreadCount: () => {
    return apiClient.get('/notifications/count/');
  },

  // Get preferences
  getPreferences: () => {
    return apiClient.get('/notifications/preferences/');
  },

  // Update preferences
  updatePreferences: (data) => {
    return apiClient.put('/notifications/preferences/', data);
  },

  // Send test email
  sendTestEmail: () => {
    return apiClient.post('/notifications/email/test/');
  },

  // Get email history
  getEmailHistory: (params = {}) => {
    return apiClient.get('/notifications/email/history/', { params });
  },

  // Get digest
  getDigest: () => {
    return apiClient.get('/notifications/email/digest/');
  },
};