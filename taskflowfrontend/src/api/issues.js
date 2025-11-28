// src/api/issues.js - Issues API Module

export const issuesAPI = {
  // Get all issues
  getIssues: (params = {}) => {
    return apiClient.get('/issues/', { params });
  },

  // Get single issue
  getIssue: (id) => {
    return apiClient.get(`/issues/${id}/`);
  },

  // Create issue
  createIssue: (data) => {
    return apiClient.post('/issues/', data);
  },

  // Update issue
  updateIssue: (id, data) => {
    return apiClient.put(`/issues/${id}/`, data);
  },

  // Delete issue
  deleteIssue: (id) => {
    return apiClient.delete(`/issues/${id}/`);
  },

  // Add comment
  addComment: (id, data) => {
    return apiClient.post(`/issues/${id}/comments/`, data);
  },

  // Update comment
  updateComment: (id, commentId, data) => {
    return apiClient.put(`/issues/${id}/comments/${commentId}/`, data);
  },

  // Delete comment
  deleteComment: (id, commentId) => {
    return apiClient.delete(`/issues/${id}/comments/${commentId}/`);
  },

  // Upload attachment
  uploadAttachment: (id, file) => {
    const formData = new FormData();
    formData.append('file', file);
    return apiClient.post(`/issues/${id}/attachments/`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
  },

  // Get activity log
  getActivityLog: (id) => {
    return apiClient.get(`/issues/${id}/activity/`);
  },

  // Change issue status
  changeStatus: (id, status) => {
    return apiClient.post(`/issues/${id}/status/`, { status });
  },

  // Assign issue
  assignIssue: (id, assignee) => {
    return apiClient.patch(`/issues/${id}/assign/`, { assignee });
  },
};