export const sprintsAPI = {
  // Get all sprints
  getSprints: (params = {}) => {
    return apiClient.get('/sprints/', { params });
  },

  // Get single sprint
  getSprint: (id) => {
    return apiClient.get(`/sprints/${id}/`);
  },

  // Create sprint
  createSprint: (data) => {
    return apiClient.post('/sprints/', data);
  },

  // Update sprint
  updateSprint: (id, data) => {
    return apiClient.put(`/sprints/${id}/`, data);
  },

  // Delete sprint
  deleteSprint: (id) => {
    return apiClient.delete(`/sprints/${id}/`);
  },

  // Start sprint
  startSprint: (id) => {
    return apiClient.post(`/sprints/${id}/start/`);
  },

  // Complete sprint
  completeSprint: (id) => {
    return apiClient.post(`/sprints/${id}/complete/`);
  },

  // Get sprint report
  getReport: (id) => {
    return apiClient.get(`/sprints/${id}/report/`);
  },

  // Add issues to sprint
  addIssues: (id, data) => {
    return apiClient.post(`/sprints/${id}/add-issues/`, data);
  },

  // Remove issues from sprint
  removeIssues: (id, data) => {
    return apiClient.post(`/sprints/${id}/remove-issues/`, data);
  },

  // Get burndown data
  getBurndown: (id) => {
    return apiClient.get(`/sprints/${id}/burndown/`);
  },

  // Get active sprint
  getActiveSprint: () => {
    return apiClient.get('/sprints/active/');
  },
};
