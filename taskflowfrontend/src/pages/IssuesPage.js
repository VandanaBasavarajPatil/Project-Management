// src/pages/IssuesPage.js - Issues Listing Page

import React, { useEffect, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { useIssue } from '../hooks/useIssue';
import { usePagination } from '../hooks/usePagination';
import { useDebounce } from '../hooks/useDebounce';
import '../components/Issues/Issues.css';

// Issue Card Component
const IssueCard = ({ issue }) => (
  <Link to={`/issues/${issue.id}`} className="issue-card">
    <div className="issue-header">
      <span className="issue-id">#{issue.id}</span>
      <span className={`issue-type-badge ${issue.issue_type?.toLowerCase()}`}>
        {issue.issue_type}
      </span>
      <span className={`priority-badge ${issue.priority?.toLowerCase()}`}>
        {issue.priority}
      </span>
    </div>
    <h3 className="issue-title">{issue.title}</h3>
    <p className="issue-description">{issue.description?.substring(0, 100)}...</p>
    <div className="issue-footer">
      <div className="issue-assignee">
        {issue.assignee ? (
          <>
            <span className="assignee-avatar">
              {issue.assignee.name?.charAt(0).toUpperCase() || 'A'}
            </span>
            <span className="assignee-name">{issue.assignee.name}</span>
          </>
        ) : (
          <span className="unassigned">Unassigned</span>
        )}
      </div>
      <span className={`status-badge ${issue.status?.toLowerCase()}`}>
        {issue.status}
      </span>
    </div>
  </Link>
);

// Issue Filters Component
const IssueFilters = ({ onFilterChange, onStatusChange, onPriorityChange, status, priority }) => {
  const issueTypes = ['Story', 'Task', 'Bug', 'Epic', 'Subtask'];
  const statuses = ['Open', 'In Progress', 'In Review', 'Resolved', 'Closed'];
  const priorities = ['Low', 'Medium', 'High', 'Critical'];

  return (
    <div className="issue-filters">
      <div className="filter-group">
        <label>Type</label>
        <div className="filter-buttons">
          {issueTypes.map(type => (
            <button
              key={type}
              className="filter-btn"
              onClick={() => onFilterChange(type)}
            >
              {type}
            </button>
          ))}
        </div>
      </div>

      <div className="filter-group">
        <label>Status</label>
        <select
          value={status}
          onChange={(e) => onStatusChange(e.target.value)}
          className="filter-select"
        >
          <option value="">All Status</option>
          {statuses.map(s => (
            <option key={s} value={s}>{s}</option>
          ))}
        </select>
      </div>

      <div className="filter-group">
        <label>Priority</label>
        <select
          value={priority}
          onChange={(e) => onPriorityChange(e.target.value)}
          className="filter-select"
        >
          <option value="">All Priorities</option>
          {priorities.map(p => (
            <option key={p} value={p}>{p}</option>
          ))}
        </select>
      </div>
    </div>
  );
};

// Main Issues Page Component
const IssuesPage = () => {
  const [searchParams] = useSearchParams();
  const { issues, loading, error, fetchIssues } = useIssue();
  const [searchQuery, setSearchQuery] = useState('');
  const debouncedSearch = useDebounce(searchQuery, 500);
  const [filteredIssues, setFilteredIssues] = useState([]);
  const [filters, setFilters] = useState({
    type: '',
    status: searchParams.get('status') || '',
    priority: '',
  });
  const pagination = usePagination(1, 20);

  useEffect(() => {
    const params = {};
    if (filters.status) params.status = filters.status;
    if (filters.priority) params.priority = filters.priority;
    if (debouncedSearch) params.search = debouncedSearch;
    fetchIssues(params);
  }, [filters, debouncedSearch]);

  // Filter issues on client side
  useEffect(() => {
    let filtered = issues;

    if (filters.type) {
      filtered = filtered.filter(i =>
        i.issue_type?.toLowerCase() === filters.type.toLowerCase()
      );
    }

    if (filters.status) {
      filtered = filtered.filter(i =>
        i.status?.toLowerCase() === filters.status.toLowerCase()
      );
    }

    if (filters.priority) {
      filtered = filtered.filter(i =>
        i.priority?.toLowerCase() === filters.priority.toLowerCase()
      );
    }

    setFilteredIssues(filtered);
    pagination.setTotalItems(filtered.length);
  }, [issues, filters]);

  const paginatedIssues = filteredIssues.slice(
    pagination.getOffset(),
    pagination.getOffset() + pagination.itemsPerPage
  );

  if (loading) {
    return (
      <div className="issues-page">
        <div className="loading-state">
          <div className="loading-spinner"></div>
          <p>Loading issues...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="issues-page">
      {/* Page Header */}
      <div className="page-header">
        <div className="header-content">
          <h1>Issues</h1>
          <p>Track and manage all project issues</p>
        </div>
        <Link to="/issues/new" className="btn btn-primary">
          + New Issue
        </Link>
      </div>

      {/* Error Message */}
      {error && (
        <div className="error-message">
          <span>⚠️</span>
          <p>{error}</p>
          <button onClick={fetchIssues} className="link">Retry</button>
        </div>
      )}

      {/* Search and Filters */}
      <div className="issues-controls">
        <div className="search-box">
          <input
            type="text"
            placeholder="Search issues by title or description..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="search-input"
          />
          <span className="search-icon">🔍</span>
        </div>
      </div>

      {/* Filters */}
      <IssueFilters
        onFilterChange={(type) => setFilters({ ...filters, type })}
        onStatusChange={(status) => setFilters({ ...filters, status })}
        onPriorityChange={(priority) => setFilters({ ...filters, priority })}
        status={filters.status}
        priority={filters.priority}
      />

      {/* Issues List */}
      {filteredIssues.length === 0 ? (
        <div className="empty-state">
          <div className="empty-icon">📋</div>
          <h3>No issues found</h3>
          <p>
            {issues.length === 0
              ? 'Create your first issue to get started'
              : 'No issues match your search criteria'}
          </p>
          <Link to="/issues/new" className="btn btn-primary">
            Create Issue
          </Link>
        </div>
      ) : (
        <>
          <div className="issues-list">
            {paginatedIssues.map(issue => (
              <IssueCard key={issue.id} issue={issue} />
            ))}
          </div>

          {/* Pagination */}
          {pagination.totalPages > 1 && (
            <div className="pagination">
              <button
                onClick={pagination.prevPage}
                disabled={pagination.currentPage === 1}
                className="pagination-btn"
              >
                ← Previous
              </button>
              <div className="pagination-info">
                Page {pagination.currentPage} of {pagination.totalPages} (
                {filteredIssues.length} total)
              </div>
              <button
                onClick={pagination.nextPage}
                disabled={pagination.currentPage === pagination.totalPages}
                className="pagination-btn"
              >
                Next →
              </button>
            </div>
          )}
        </>
      )}

      {/* Stats */}
      <div className="issues-stats">
        <div className="stat">
          <span className="stat-label">Total Issues</span>
          <span className="stat-value">{filteredIssues.length}</span>
        </div>
        <div className="stat">
          <span className="stat-label">Open</span>
          <span className="stat-value">
            {filteredIssues.filter(i => i.status === 'Open').length}
          </span>
        </div>
        <div className="stat">
          <span className="stat-label">In Progress</span>
          <span className="stat-value">
            {filteredIssues.filter(i => i.status === 'In Progress').length}
          </span>
        </div>
        <div className="stat">
          <span className="stat-label">Critical</span>
          <span className="stat-value">
            {filteredIssues.filter(i => i.priority === 'Critical').length}
          </span>
        </div>
      </div>
    </div>
  );
};

export default IssuesPage;