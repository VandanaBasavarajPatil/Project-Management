// src/context/IssueContext.js - Issue Management Context

import React, { createContext, useState, useCallback } from 'react';
import issuesAPI from '../api/issues';

export const IssueContext = createContext();

export const IssueProvider = ({ children }) => {
  const [issues, setIssues] = useState([]);
  const [currentIssue, setCurrentIssue] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [filters, setFilters] = useState({
    status: [],
    priority: [],
    assignee: [],
    type: [],
  });

  const fetchIssues = useCallback(async (params = {}) => {
    try {
      setLoading(true);
      setError(null);
      const response = await issuesAPI.getAll(params);
      setIssues(response.results || response);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }, []);

  const selectIssue = useCallback(async (id) => {
    try {
      setLoading(true);
      const issue = await issuesAPI.getById(id);
      setCurrentIssue(issue);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }, []);

  const createIssue = useCallback(
    async (data) => {
      try {
        setLoading(true);
        const newIssue = await issuesAPI.create(data);
        setIssues([newIssue, ...issues]);
        return newIssue;
      } catch (err) {
        setError(err.message);
        return null;
      } finally {
        setLoading(false);
      }
    },
    [issues]
  );

  const updateIssue = useCallback(
    async (id, data) => {
      try {
        setLoading(true);
        const updated = await issuesAPI.update(id, data);
        setIssues(issues.map((i) => (i.id === id ? updated : i)));
        if (currentIssue?.id === id) setCurrentIssue(updated);
        return updated;
      } catch (err) {
        setError(err.message);
        return null;
      } finally {
        setLoading(false);
      }
    },
    [issues, currentIssue]
  );

  const deleteIssue = useCallback(
    async (id) => {
      try {
        await issuesAPI.delete(id);
        setIssues(issues.filter((i) => i.id !== id));
        if (currentIssue?.id === id) setCurrentIssue(null);
        return true;
      } catch (err) {
        setError(err.message);
        return false;
      }
    },
    [issues, currentIssue]
  );

  const changeStatus = useCallback(
    async (id, newStatus) => {
      try {
        const updated = await issuesAPI.updateStatus(id, newStatus);
        setIssues(issues.map((i) => (i.id === id ? updated : i)));
        if (currentIssue?.id === id) setCurrentIssue(updated);
        return updated;
      } catch (err) {
        setError(err.message);
        return null;
      }
    },
    [issues, currentIssue]
  );

  const assignIssue = useCallback(
    async (id, userId) => {
      try {
        const updated = await issuesAPI.assign(id, userId);
        setIssues(issues.map((i) => (i.id === id ? updated : i)));
        if (currentIssue?.id === id) setCurrentIssue(updated);
        return updated;
      } catch (err) {
        setError(err.message);
        return null;
      }
    },
    [issues, currentIssue]
  );

  const setIssueFilters = useCallback((newFilters) => {
    setFilters((prev) => ({ ...prev, ...newFilters }));
  }, []);

  const clearFilters = useCallback(() => {
    setFilters({
      status: [],
      priority: [],
      assignee: [],
      type: [],
    });
  }, []);

  const value = {
    issues,
    currentIssue,
    loading,
    error,
    filters,
    fetchIssues,
    selectIssue,
    createIssue,
    updateIssue,
    deleteIssue,
    changeStatus,
    assignIssue,
    setIssueFilters,
    clearFilters,
  };

  return (
    <IssueContext.Provider value={value}>{children}</IssueContext.Provider>
  );
};

export default IssueContext;