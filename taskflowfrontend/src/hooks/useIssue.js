import { useState, useCallback } from 'react';
import apiClient from '../api/client';

export const useIssue = () => {
  const [issues, setIssues] = useState([]);
  const [currentIssue, setCurrentIssue] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const fetchIssues = useCallback(async (params = {}) => {
    setLoading(true);
    try {
      const response = await apiClient.get('/issues/', { params });
      setIssues(response.data.results || response.data);
      setError(null);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to fetch issues');
    } finally {
      setLoading(false);
    }
  }, []);

  const getIssue = useCallback(async (id) => {
    setLoading(true);
    try {
      const response = await apiClient.get(`/issues/${id}/`);
      setCurrentIssue(response.data);
      setError(null);
      return response.data;
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to fetch issue');
    } finally {
      setLoading(false);
    }
  }, []);

  const createIssue = useCallback(async (issueData) => {
    setLoading(true);
    try {
      const response = await apiClient.post('/issues/', issueData);
      setIssues([...issues, response.data]);
      setError(null);
      return response.data;
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to create issue');
      throw err;
    } finally {
      setLoading(false);
    }
  }, [issues]);

  const updateIssue = useCallback(async (id, issueData) => {
    setLoading(true);
    try {
      const response = await apiClient.put(`/issues/${id}/`, issueData);
      setIssues(issues.map(i => i.id === id ? response.data : i));
      if (currentIssue?.id === id) {
        setCurrentIssue(response.data);
      }
      setError(null);
      return response.data;
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to update issue');
      throw err;
    } finally {
      setLoading(false);
    }
  }, [issues, currentIssue]);

  return {
    issues,
    currentIssue,
    loading,
    error,
    fetchIssues,
    getIssue,
    createIssue,
    updateIssue,
  };
};