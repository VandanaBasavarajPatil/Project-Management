// src/api/auth.js - Authentication API Endpoints

import apiClient from './client';

const auth = {
  // User Registration
  register: async (email, password, name) => {
    try {
      const response = await apiClient.post('/auth/register/', {
        email,
        password,
        name,
      });
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // User Login
  login: async (email, password) => {
    try {
      const response = await apiClient.post('/auth/login/', {
        email,
        password,
      });
      const { access, refresh } = response.data;
      localStorage.setItem('access_token', access);
      localStorage.setItem('refresh_token', refresh);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // User Logout
  logout: async () => {
    try {
      await apiClient.post('/auth/logout/');
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
    } catch (error) {
      // Even if request fails, clear local storage
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
      throw error;
    }
  },

  // Refresh Token
  refreshToken: async () => {
    try {
      const refreshToken = localStorage.getItem('refresh_token');
      const response = await apiClient.post('/auth/token-refresh/', {
        refresh: refreshToken,
      });
      const { access } = response.data;
      localStorage.setItem('access_token', access);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Get Current User
  getCurrentUser: async () => {
    try {
      const response = await apiClient.get('/auth/user/');
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Update User Profile
  updateProfile: async (data) => {
    try {
      const response = await apiClient.patch('/auth/user/', data);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Change Password
  changePassword: async (oldPassword, newPassword) => {
    try {
      const response = await apiClient.post('/auth/change-password/', {
        old_password: oldPassword,
        new_password: newPassword,
      });
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Get All Users
  getAllUsers: async () => {
    try {
      const response = await apiClient.get('/auth/users/');
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Check if token is valid
  isAuthenticated: () => {
    return !!localStorage.getItem('access_token');
  },

  // Get stored token
  getToken: () => {
    return localStorage.getItem('access_token');
  },

  // Clear all auth data
  clearAuth: () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    localStorage.removeItem('user');
  },
};

export default auth;