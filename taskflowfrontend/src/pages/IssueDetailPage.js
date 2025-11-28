// src/pages/IssueDetailPage.js - Issue Detail Page

import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useIssue } from '../hooks/useIssue';
import apiClient from '../api/client';
import '../components/Issues/Issues.css';

// Issue Comments Component
const CommentsSection = ({ issueId, comments }) => {
  const [newComment, setNewComment] = useState('');
  const [loading, setLoading] = useState(false);

  const handleAddComment = async (e) => {
    e.preventDefault();
    if (!newComment.trim()) return;

    try {
      setLoading(true);
      await apiClient.post(`/issues/${issueId}/comments/`, {
        content: newComment,
      });
      setNewComment('');
      // Refresh comments - would need to pass callback
    } catch (err) {
      console.error('Error adding comment:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="comments-section">
      <h3>Comments ({comments?.length || 0})</h3>

      {/* Add Comment Form */}
      <form onSubmit={handleAddComment} className="comment-form">
        <textarea
          value={newComment}
          onChange={(e) => setNewComment(e.target.value)}
          placeholder="Add a comment..."
          className="comment-input"
          disabled={loading}
        />
        <button type="submit" className="btn btn-primary btn-sm" disabled={loading}>
          {loading ? 'Adding...' : 'Add Comment'}
        </button>
      </form>

      {/* Comments List */}
      <div className="comments-list">
        {comments?.map(comment => (
          <div key={comment.id} className="comment-item">
            <div className="comment-avatar">
              {comment.author?.name?.charAt(0).toUpperCase() || 'U'}
            </div>
            <div className="comment-body">
              <div className="comment-header">
                <span className="comment-author">{comment.author?.name}</span>
                <span className="comment-date">
                  {new Date(comment.created_at).toLocaleDateString()}
                </span>
              </div>
              <p className="comment-text">{comment.content}</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

// Issue Details Sidebar Component
const IssueDetailsSidebar = ({ issue, onUpdate }) => {
  const [isEditing, setIsEditing] = useState(false);
  const [editData, setEditData] = useState({
    status: issue.status || '',
    priority: issue.priority || '',
    assignee: issue.assignee?.id || '',
  });

  const handleSave = async () => {
    try {
      await apiClient.patch(`/issues/${issue.id}/`, editData);
      setIsEditing(false);
      onUpdate();
    } catch (err) {
      console.error('Error updating issue:', err);
    }
  };

  return (
    <div className="issue-details-sidebar">
      <div className="sidebar-section">
        <h4>Details</h4>

        {/* Status */}
        <div className="detail-field">
          <label>Status</label>
          {isEditing ? (
            <select
              value={editData.status}
              onChange={(e) => setEditData({ ...editData, status: e.target.value })}
              className="field-input"
            >
              <option>Open</option>
              <option>In Progress</option>
              <option>In Review</option>
              <option>Resolved</option>
              <option>Closed</option>
            </select>
          ) : (
            <span className={`status-badge ${issue.status?.toLowerCase()}`}>
              {issue.status}
            </span>
          )}
        </div>

        {/* Priority */}
        <div className="detail-field">
          <label>Priority</label>
          {isEditing ? (
            <select
              value={editData.priority}
              onChange={(e) => setEditData({ ...editData, priority: e.target.value })}
              className="field-input"
            >
              <option>Low</option>
              <option>Medium</option>
              <option>High</option>
              <option>Critical</option>
            </select>
          ) : (
            <span className={`priority-badge ${issue.priority?.toLowerCase()}`}>
              {issue.priority}
            </span>
          )}
        </div>

        {/* Assignee */}
        <div className="detail-field">
          <label>Assignee</label>
          {isEditing ? (
            <input
              type="text"
              value={editData.assignee}
              onChange={(e) => setEditData({ ...editData, assignee: e.target.value })}
              className="field-input"
              placeholder="Assignee ID"
            />
          ) : (
            <span className="assignee-info">
              {issue.assignee ? (
                <>
                  <span className="assignee-avatar">
                    {issue.assignee.name?.charAt(0).toUpperCase()}
                  </span>
                  {issue.assignee.name}
                </>
              ) : (
                'Unassigned'
              )}
            </span>
          )}
        </div>

        {/* Edit Buttons */}
        {isEditing ? (
          <div className="button-group">
            <button onClick={handleSave} className="btn btn-primary btn-sm">
              Save
            </button>
            <button onClick={() => setIsEditing(false)} className="btn btn-secondary btn-sm">
              Cancel
            </button>
          </div>
        ) : (
          <button onClick={() => setIsEditing(true)} className="btn btn-secondary btn-block">
            Edit
          </button>
        )}
      </div>

      {/* Metadata */}
      <div className="sidebar-section">
        <h4>Metadata</h4>
        <div className="metadata-items">
          <div className="metadata-item">
            <span className="label">Type</span>
            <span className="value">{issue.issue_type}</span>
          </div>
          <div className="metadata-item">
            <span className="label">Created</span>
            <span className="value">{new Date(issue.created_at).toLocaleDateString()}</span>
          </div>
          <div className="metadata-item">
            <span className="label">Updated</span>
            <span className="value">{new Date(issue.updated_at).toLocaleDateString()}</span>
          </div>
          {issue.story_points && (
            <div className="metadata-item">
              <span className="label">Story Points</span>
              <span className="value">{issue.story_points}</span>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

// Main Issue Detail Component
const IssueDetailPage = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const { currentIssue, getIssue, loading, error } = useIssue();
  const [issue, setIssue] = useState(null);
  const [comments, setComments] = useState([]);

  useEffect(() => {
    if (id) {
      loadIssue();
    }
  }, [id]);

  const loadIssue = async () => {
    try {
      const issueData = await getIssue(id);
      setIssue(issueData);
      // Fetch comments
      const commentsResponse = await apiClient.get(`/issues/${id}/comments/`);
      setComments(commentsResponse.data.results || commentsResponse.data || []);
    } catch (err) {
      console.error('Error loading issue:', err);
    }
  };

  if (loading) {
    return (
      <div className="issue-detail-page">
        <div className="loading-state">
          <div className="loading-spinner"></div>
          <p>Loading issue...</p>
        </div>
      </div>
    );
  }

  if (error || !issue) {
    return (
      <div className="issue-detail-page">
        <div className="error-message">
          <span>⚠️</span>
          <p>{error || 'Issue not found'}</p>
          <button onClick={() => navigate('/issues')} className="btn btn-primary">
            Back to Issues
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="issue-detail-page">
      {/* Header */}
      <div className="page-header">
        <button onClick={() => navigate('/issues')} className="back-btn">
          ← Back to Issues
        </button>
        <div className="header-actions">
          <button className="btn btn-secondary">Edit</button>
          <button className="btn btn-danger">Delete</button>
        </div>
      </div>

      {/* Main Content */}
      <div className="issue-detail-container">
        <div className="issue-main-content">
          {/* Title and Description */}
          <div className="issue-content">
            <div className="issue-header">
              <h1>#{issue.id} - {issue.title}</h1>
              <span className={`issue-type-badge ${issue.issue_type?.toLowerCase()}`}>
                {issue.issue_type}
              </span>
            </div>

            <div className="issue-description">
              <h3>Description</h3>
              <p>{issue.description || 'No description provided'}</p>
            </div>

            {/* Comments */}
            <CommentsSection issueId={id} comments={comments} />
          </div>

          {/* Sidebar */}
          <IssueDetailsSidebar issue={issue} onUpdate={loadIssue} />
        </div>
      </div>
    </div>
  );
};

export default IssueDetailPage;