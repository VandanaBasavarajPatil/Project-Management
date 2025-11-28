// src/pages/SprintsPage.js - Sprint Management Page

import React, { useEffect, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import apiClient from '../api/client';
import '../components/Sprints/Sprints.css';

// Sprint Card Component
const SprintCard = ({ sprint, onDelete }) => {
  const progressPercentage = sprint.total_points > 0
    ? Math.round((sprint.completed_points / sprint.total_points) * 100)
    : 0;

  const handleDelete = async () => {
    if (window.confirm('Are you sure you want to delete this sprint?')) {
      try {
        await apiClient.delete(`/sprints/${sprint.id}/`);
        onDelete(sprint.id);
      } catch (err) {
        console.error('Error deleting sprint:', err);
        alert('Failed to delete sprint');
      }
    }
  };

  return (
    <div className="sprint-card">
      <div className="sprint-header">
        <h3>{sprint.name}</h3>
        <span className={`sprint-status ${sprint.status?.toLowerCase()}`}>
          {sprint.status || 'Planning'}
        </span>
      </div>

      <div className="sprint-dates">
        <p>
          <strong>Start:</strong> {new Date(sprint.start_date).toLocaleDateString()}
        </p>
        <p>
          <strong>End:</strong> {new Date(sprint.end_date).toLocaleDateString()}
        </p>
      </div>

      <div className="sprint-progress">
        <div className="progress-bar">
          <div className="progress-fill" style={{ width: `${progressPercentage}%` }}></div>
        </div>
        <p className="progress-text">{progressPercentage}% Complete</p>
      </div>

      <div className="sprint-stats">
        <div className="stat">
          <span className="label">Issues</span>
          <span className="value">{sprint.total_issues || 0}</span>
        </div>
        <div className="stat">
          <span className="label">Points</span>
          <span className="value">
            {sprint.completed_points || 0}/{sprint.total_points || 0}
          </span>
        </div>
        <div className="stat">
          <span className="label">Velocity</span>
          <span className="value">{sprint.velocity || 0}</span>
        </div>
      </div>

      <div className="sprint-actions">
        <Link to={`/sprints/${sprint.id}`} className="btn btn-secondary btn-sm">
          View Details
        </Link>
        {sprint.status === 'Planning' && (
          <button className="btn btn-primary btn-sm">Start Sprint</button>
        )}
        <button
          onClick={handleDelete}
          className="btn btn-danger btn-sm"
          title="Delete Sprint"
        >
          🗑️
        </button>
      </div>
    </div>
  );
};

// Sprint Form Modal Component
const SprintFormModal = ({ onClose, onSubmit }) => {
  const [formData, setFormData] = useState({
    name: '',
    description: '',
    start_date: new Date().toISOString().split('T')[0],
    end_date: new Date(Date.now() + 14 * 24 * 60 * 60 * 1000).toISOString().split('T')[0],
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await apiClient.post('/sprints/', formData);
      onSubmit();
      onClose();
    } catch (err) {
      console.error('Error creating sprint:', err);
      alert('Failed to create sprint');
    }
  };

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content" onClick={(e) => e.stopPropagation()}>
        <div className="modal-header">
          <h2>Create New Sprint</h2>
          <button onClick={onClose} className="close-btn">✕</button>
        </div>

        <form onSubmit={handleSubmit} className="form">
          <div className="form-group">
            <label>Sprint Name</label>
            <input
              type="text"
              name="name"
              value={formData.name}
              onChange={handleChange}
              placeholder="Sprint 1"
              required
            />
          </div>

          <div className="form-group">
            <label>Description</label>
            <textarea
              name="description"
              value={formData.description}
              onChange={handleChange}
              placeholder="Sprint description..."
              rows="4"
            />
          </div>

          <div className="form-row">
            <div className="form-group">
              <label>Start Date</label>
              <input
                type="date"
                name="start_date"
                value={formData.start_date}
                onChange={handleChange}
                required
              />
            </div>

            <div className="form-group">
              <label>End Date</label>
              <input
                type="date"
                name="end_date"
                value={formData.end_date}
                onChange={handleChange}
                required
              />
            </div>
          </div>

          <div className="form-actions">
            <button type="submit" className="btn btn-primary">
              Create Sprint
            </button>
            <button type="button" onClick={onClose} className="btn btn-secondary">
              Cancel
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

// Main Sprints Page Component
const SprintsPage = () => {
  const [sprints, setSprints] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [showForm, setShowForm] = useState(false);
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    fetchSprints();
  }, []);

  const fetchSprints = async () => {
    try {
      setLoading(true);
      const response = await apiClient.get('/sprints/');
      setSprints(response.data.results || response.data);
      setError(null);
    } catch (err) {
      console.error('Error fetching sprints:', err);
      setError('Failed to load sprints');
    } finally {
      setLoading(false);
    }
  };

  const handleDeleteSprint = (id) => {
    setSprints(sprints.filter(s => s.id !== id));
  };

  const handleCreateSprint = () => {
    fetchSprints();
  };

  const filteredSprints = sprints.filter(sprint => {
    if (filter === 'all') return true;
    return sprint.status?.toLowerCase() === filter.toLowerCase();
  });

  if (loading) {
    return (
      <div className="sprints-page">
        <div className="loading-state">
          <div className="loading-spinner"></div>
          <p>Loading sprints...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="sprints-page">
      {/* Page Header */}
      <div className="page-header">
        <div className="header-content">
          <h1>Sprints</h1>
          <p>Plan and manage your sprints</p>
        </div>
        <button onClick={() => setShowForm(true)} className="btn btn-primary">
          + New Sprint
        </button>
      </div>

      {/* Error Message */}
      {error && (
        <div className="error-message">
          <span>⚠️</span>
          <p>{error}</p>
          <button onClick={fetchSprints} className="link">Retry</button>
        </div>
      )}

      {/* Filters */}
      <div className="sprint-filters">
        <button
          className={`filter-btn ${filter === 'all' ? 'active' : ''}`}
          onClick={() => setFilter('all')}
        >
          All Sprints
        </button>
        <button
          className={`filter-btn ${filter === 'planning' ? 'active' : ''}`}
          onClick={() => setFilter('planning')}
        >
          Planning
        </button>
        <button
          className={`filter-btn ${filter === 'active' ? 'active' : ''}`}
          onClick={() => setFilter('active')}
        >
          Active
        </button>
        <button
          className={`filter-btn ${filter === 'completed' ? 'active' : ''}`}
          onClick={() => setFilter('completed')}
        >
          Completed
        </button>
      </div>

      {/* Sprints Grid */}
      {filteredSprints.length === 0 ? (
        <div className="empty-state">
          <div className="empty-icon">🏃</div>
          <h3>No sprints found</h3>
          <p>Create your first sprint to get started</p>
          <button onClick={() => setShowForm(true)} className="btn btn-primary">
            Create Sprint
          </button>
        </div>
      ) : (
        <div className="sprints-grid">
          {filteredSprints.map(sprint => (
            <SprintCard
              key={sprint.id}
              sprint={sprint}
              onDelete={handleDeleteSprint}
            />
          ))}
        </div>
      )}

      {/* Sprint Form Modal */}
      {showForm && (
        <SprintFormModal
          onClose={() => setShowForm(false)}
          onSubmit={handleCreateSprint}
        />
      )}

      {/* Stats */}
      <div className="sprints-stats">
        <div className="stat">
          <span className="stat-label">Total Sprints</span>
          <span className="stat-value">{sprints.length}</span>
        </div>
        <div className="stat">
          <span className="stat-label">Active</span>
          <span className="stat-value">
            {sprints.filter(s => s.status === 'active').length}
          </span>
        </div>
        <div className="stat">
          <span className="stat-label">Planning</span>
          <span className="stat-value">
            {sprints.filter(s => s.status === 'planning').length}
          </span>
        </div>
        <div className="stat">
          <span className="stat-label">Completed</span>
          <span className="stat-value">
            {sprints.filter(s => s.status === 'completed').length}
          </span>
        </div>
      </div>
    </div>
  );
};

export default SprintsPage;