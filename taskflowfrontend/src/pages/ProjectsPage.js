// src/pages/ProjectsPage.js - Projects Listing Page

import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { useProject } from '../hooks/useProject';
import { usePagination } from '../hooks/usePagination';
import { useDebounce } from '../hooks/useDebounce';
import '../components/Projects/Projects.css';

// Project Card Component
const ProjectCard = ({ project }) => (
  <Link to={`/projects/${project.id}`} className="project-card">
    <div className="project-card-header">
      <h3>{project.name}</h3>
      <span className={`status-badge ${project.status?.toLowerCase() || 'active'}`}>
        {project.status || 'Active'}
      </span>
    </div>
    <p className="project-description">{project.description || 'No description'}</p>
    <div className="project-stats">
      <div className="stat">
        <span className="stat-label">Issues</span>
        <span className="stat-value">{project.total_issues || 0}</span>
      </div>
      <div className="stat">
        <span className="stat-label">Members</span>
        <span className="stat-value">{project.total_members || 0}</span>
      </div>
      <div className="stat">
        <span className="stat-label">Progress</span>
        <span className="stat-value">{project.progress || 0}%</span>
      </div>
    </div>
    <div className="project-members">
      {project.members?.slice(0, 3).map((member, idx) => (
        <span key={idx} className="member-avatar" title={member.name}>
          {member.name?.charAt(0).toUpperCase() || 'M'}
        </span>
      ))}
      {project.members?.length > 3 && (
        <span className="member-more">+{project.members.length - 3}</span>
      )}
    </div>
  </Link>
);

// Filters Component
const ProjectFilters = ({ onFilterChange, searchValue }) => {
  const [selectedStatus, setSelectedStatus] = useState('all');

  const handleStatusChange = (status) => {
    setSelectedStatus(status);
    onFilterChange({ status: status === 'all' ? '' : status });
  };

  return (
    <div className="project-filters">
      <div className="filter-group">
        <label>Status</label>
        <div className="filter-buttons">
          <button
            className={`filter-btn ${selectedStatus === 'all' ? 'active' : ''}`}
            onClick={() => handleStatusChange('all')}
          >
            All
          </button>
          <button
            className={`filter-btn ${selectedStatus === 'active' ? 'active' : ''}`}
            onClick={() => handleStatusChange('active')}
          >
            Active
          </button>
          <button
            className={`filter-btn ${selectedStatus === 'archived' ? 'active' : ''}`}
            onClick={() => handleStatusChange('archived')}
          >
            Archived
          </button>
          <button
            className={`filter-btn ${selectedStatus === 'completed' ? 'active' : ''}`}
            onClick={() => handleStatusChange('completed')}
          >
            Completed
          </button>
        </div>
      </div>
    </div>
  );
};

// Main Projects Page Component
const ProjectsPage = () => {
  const { projects, loading, error, fetchProjects } = useProject();
  const [searchQuery, setSearchQuery] = useState('');
  const debouncedSearch = useDebounce(searchQuery, 500);
  const [filteredProjects, setFilteredProjects] = useState([]);
  const [filters, setFilters] = useState({});
  const pagination = usePagination(1, 12);

  useEffect(() => {
    fetchProjects();
  }, []);

  // Filter projects based on search and filters
  useEffect(() => {
    let filtered = projects;

    // Apply search filter
    if (debouncedSearch) {
      filtered = filtered.filter(p =>
        p.name.toLowerCase().includes(debouncedSearch.toLowerCase()) ||
        p.description?.toLowerCase().includes(debouncedSearch.toLowerCase())
      );
    }

    // Apply status filter
    if (filters.status) {
      filtered = filtered.filter(p =>
        p.status?.toLowerCase() === filters.status.toLowerCase()
      );
    }

    setFilteredProjects(filtered);
    pagination.setTotalItems(filtered.length);
  }, [projects, debouncedSearch, filters, pagination]);

  const paginatedProjects = filteredProjects.slice(
    pagination.getOffset(),
    pagination.getOffset() + pagination.itemsPerPage
  );

  if (loading) {
    return (
      <div className="projects-page">
        <div className="loading-state">
          <div className="loading-spinner"></div>
          <p>Loading projects...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="projects-page">
      {/* Page Header */}
      <div className="page-header">
        <div className="header-content">
          <h1>Projects</h1>
          <p>Manage all your projects in one place</p>
        </div>
        <Link to="/projects/new" className="btn btn-primary">
          + New Project
        </Link>
      </div>

      {/* Error Message */}
      {error && (
        <div className="error-message">
          <span>⚠️</span>
          <p>{error}</p>
          <button onClick={fetchProjects} className="link">Retry</button>
        </div>
      )}

      {/* Search and Filters */}
      <div className="projects-controls">
        <div className="search-box">
          <input
            type="text"
            placeholder="Search projects..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="search-input"
          />
          <span className="search-icon">🔍</span>
        </div>
        <ProjectFilters onFilterChange={setFilters} searchValue={searchQuery} />
      </div>

      {/* Projects Grid */}
      {filteredProjects.length === 0 ? (
        <div className="empty-state">
          <div className="empty-icon">📁</div>
          <h3>No projects found</h3>
          <p>
            {projects.length === 0
              ? 'Create your first project to get started'
              : 'No projects match your search criteria'}
          </p>
          <Link to="/projects/new" className="btn btn-primary">
            Create Project
          </Link>
        </div>
      ) : (
        <>
          <div className="projects-grid">
            {paginatedProjects.map(project => (
              <ProjectCard key={project.id} project={project} />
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
                Page {pagination.currentPage} of {pagination.totalPages}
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

      {/* Stats Footer */}
      <div className="projects-stats">
        <div className="stat">
          <span className="stat-label">Total Projects</span>
          <span className="stat-value">{projects.length}</span>
        </div>
        <div className="stat">
          <span className="stat-label">Active</span>
          <span className="stat-value">{projects.filter(p => p.status === 'active').length}</span>
        </div>
        <div className="stat">
          <span className="stat-label">Total Issues</span>
          <span className="stat-value">
            {projects.reduce((sum, p) => sum + (p.total_issues || 0), 0)}
          </span>
        </div>
        <div className="stat">
          <span className="stat-label">Team Members</span>
          <span className="stat-value">
            {projects.reduce((sum, p) => sum + (p.total_members || 0), 0)}
          </span>
        </div>
      </div>
    </div>
  );
};

export default ProjectsPage;