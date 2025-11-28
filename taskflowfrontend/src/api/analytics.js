// src/api/analytics.js - Analytics API Module

export const analyticsAPI = {
  // Get project analytics
  getProjectAnalytics: (projectId) => {
    return apiClient.get(`/projects/${projectId}/analytics/project/`);
  },

  // Get user productivity
  getUserProductivity: (projectId, userId, params = {}) => {
    return apiClient.get(`/projects/${projectId}/analytics/user/${userId}/`, { params });
  },

  // Get behavioral events
  getEvents: (projectId, params = {}) => {
    return apiClient.get(`/projects/${projectId}/analytics/events/`, { params });
  },

  // Get suggestions
  getSuggestions: (projectId, params = {}) => {
    return apiClient.get(`/projects/${projectId}/analytics/suggestions/`, { params });
  },

  // Mark suggestion as read
  markSuggestionRead: (projectId, suggestionId) => {
    return apiClient.post(`/projects/${projectId}/analytics/suggestions/${suggestionId}/read/`);
  },

  // Mark suggestion as actioned
  markSuggestionActioned: (projectId, suggestionId) => {
    return apiClient.post(`/projects/${projectId}/analytics/suggestions/${suggestionId}/action/`);
  },

  // Get dashboard metrics
  getDashboard: (projectId) => {
    return apiClient.get(`/projects/${projectId}/analytics/dashboard/`);
  },

  // Get trends
  getTrends: (projectId, params = {}) => {
    return apiClient.get(`/projects/${projectId}/analytics/trends/`, { params });
      },
};
