// src/context/ProjectContext.js - Project Management Context

import React, { createContext, useState, useCallback } from 'react';
import projectsAPI from '../api/projects';

export const ProjectContext = createContext();

export const ProjectProvider = ({ children }) => {
  const [projects, setProjects] = useState([]);
  const [currentProject, setCurrentProject] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [filters, setFilters] = useState({});

  const fetchProjects = useCallback(async (params = {}) => {
    try {
      setLoading(true);
      setError(null);
      const response = await projectsAPI.getAll(params);
      setProjects(response.results || response);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }, []);

  const selectProject = useCallback(async (id) => {
    try {
      setLoading(true);
      const project = await projectsAPI.getById(id);
      setCurrentProject(project);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }, []);

  const createProject = useCallback(
    async (data) => {
      try {
        setLoading(true);
        const newProject = await projectsAPI.create(data);
        setProjects([...projects, newProject]);
        return newProject;
      } catch (err) {
        setError(err.message);
        return null;
      } finally {
        setLoading(false);
      }
    },
    [projects]
  );

  const updateProject = useCallback(
    async (id, data) => {
      try {
        setLoading(true);
        const updated = await projectsAPI.update(id, data);
        setProjects(projects.map((p) => (p.id === id ? updated : p)));
        if (currentProject?.id === id) setCurrentProject(updated);
        return updated;
      } catch (err) {
        setError(err.message);
        return null;
      } finally {
        setLoading(false);
      }
    },
    [projects, currentProject]
  );

  const deleteProject = useCallback(
    async (id) => {
      try {
        await projectsAPI.delete(id);
        setProjects(projects.filter((p) => p.id !== id));
        if (currentProject?.id === id) setCurrentProject(null);
        return true;
      } catch (err) {
        setError(err.message);
        return false;
      }
    },
    [projects, currentProject]
  );

  const setProjectFilters = useCallback((newFilters) => {
    setFilters(newFilters);
  }, []);

  const value = {
    projects,
    currentProject,
    loading,
    error,
    filters,
    fetchProjects,
    selectProject,
    createProject,
    updateProject,
    deleteProject,
    setProjectFilters,
  };

  return (
    <ProjectContext.Provider value={value}>{children}</ProjectContext.Provider>
  );
};

export default ProjectContext;