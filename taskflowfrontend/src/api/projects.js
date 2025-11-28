// src/api/projects.js - Projects API Module

import apiClient from './client';

export const projectsAPI = {
  // Get all projects
  getProjects: (params = {}) => {
    return apiClient.get('/projects/', { params });
  },

  // Get single project
  getProject: (id) => {
    return apiClient.get(`/projects/${id}/`);
  },

  // Create project
  createProject: (data) => {
    return apiClient.post('/projects/', data);
  },

  // Update project
  updateProject: (id, data) => {
    return apiClient.put(`/projects/${id}/`, data);
  },

  // Delete project
  deleteProject: (id) => {
    return apiClient.delete(`/projects/${id}/`);
  },

  // Get project members
  getMembers: (id) => {
    return apiClient.get(`/projects/${id}/members/`);
  },

  // Add project member
  addMember: (id, data) => {
    return apiClient.post(`/projects/${id}/members/`, data);
  },

  // Remove project member
  removeMember: (id, memberId) => {
    return apiClient.delete(`/projects/${id}/members/${memberId}/`);
  },

  // Get project statuses
  getStatuses: (id) => {
    return apiClient.get(`/projects/${id}/statuses/`);
  },

  // Update project settings
  updateSettings: (id, data) => {
    return apiClient.patch(`/projects/${id}/settings/`, data);
  },

  // Archive project
  archiveProject: (id) => {
    return apiClient.post(`/projects/${id}/archive/`);
  },
};