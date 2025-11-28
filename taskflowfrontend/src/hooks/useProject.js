import { useState, useCallback } from 'react';
import apiClient from '../api/client';

export const useProject = () => {
  const [projects, setProjects] = useState([]);
  const [currentProject, setCurrentProject] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const fetchProjects = useCallback(async () => {
    setLoading(true);
    try {
      const response = await apiClient.get('/projects/');
      setProjects(response.data.results || response.data);
      setError(null);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to fetch projects');
    } finally {
      setLoading(false);
    }
  }, []);

  const getProject = useCallback(async (id) => {
    setLoading(true);
    try {
      const response = await apiClient.get(`/projects/${id}/`);
      setCurrentProject(response.data);
      setError(null);
      return response.data;
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to fetch project');
    } finally {
      setLoading(false);
    }
  }, []);

  const createProject = useCallback(async (projectData) => {
    setLoading(true);
    try {
      const response = await apiClient.post('/projects/', projectData);
      setProjects([...projects, response.data]);
      setError(null);
      return response.data;
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to create project');
      throw err;
    } finally {
      setLoading(false);
    }
  }, [projects]);

  const updateProject = useCallback(async (id, projectData) => {
    setLoading(true);
    try {
      const response = await apiClient.put(`/projects/${id}/`, projectData);
      setProjects(projects.map(p => p.id === id ? response.data : p));
      if (currentProject?.id === id) {
        setCurrentProject(response.data);
      }
      setError(null);
      return response.data;
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to update project');
      throw err;
    } finally {
      setLoading(false);
    }
  }, [projects, currentProject]);

  const deleteProject = useCallback(async (id) => {
    setLoading(true);
    try {
      await apiClient.delete(`/projects/${id}/`);
      setProjects(projects.filter(p => p.id !== id));
      setError(null);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to delete project');
      throw err;
    } finally {
      setLoading(false);
    }
  }, [projects]);

  return {
    projects,
    currentProject,
    loading,
    error,
    fetchProjects,
    getProject,
    createProject,
    updateProject,
    deleteProject,
  };
};