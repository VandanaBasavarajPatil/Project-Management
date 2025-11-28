// src/api/board.js - Board API Module

export const boardAPI = {
  // Get board view
  getBoard: (projectId) => {
    return apiClient.get(`/projects/${projectId}/board/view/`);
  },

  // Move issue on board
  moveIssue: (projectId, data) => {
    return apiClient.post(`/projects/${projectId}/board/move-issue/`, data);
  },

  // Bulk move issues
  bulkMove: (projectId, data) => {
    return apiClient.post(`/projects/${projectId}/board/bulk-move/`, data);
  },

  // Get board config
  getConfig: (projectId) => {
    return apiClient.get(`/projects/${projectId}/board/config/`);
  },

  // Update board config
  updateConfig: (projectId, data) => {
    return apiClient.put(`/projects/${projectId}/board/config/`, data);
  },

  // Get column order
  getColumnOrder: (projectId) => {
    return apiClient.get(`/projects/${projectId}/board/column-order/`);
  },

  // Update column order
  updateColumnOrder: (projectId, data) => {
    return apiClient.post(`/projects/${projectId}/board/column-order/`, data);
  },
};