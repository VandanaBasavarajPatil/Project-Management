// src/components/Projects/ProjectCard.js - Project Card Component

import React from 'react';
import { Link } from 'react-router-dom';
import '../Projects/Projects.css';

const ProjectCard = ({
  id,
  name,
  description,
  status,
  members,
  issueCount,
  completionRate,
  color,
}) => {
  return (
    <Link to={`/projects/${id}`} className="project-card">
      <div className="project-header">
        <div className={`project-icon project-icon-${color}`}>
          📊
        </div>
        <div className="project-info">
          <h3 className="project-name">{name}</h3>
          <span className={`project-status status-${status}`}>{status}</span>
        </div>
      </div>

      <p className="project-description">{description}</p>

      <div className="project-stats">
        <div className="stat-item">
          <span className="stat-label">Issues</span>
          <span className="stat-value">{issueCount}</span>
        </div>
        <div className="stat-item">
          <span className="stat-label">Progress</span>
          <span className="stat-value">{completionRate}%</span>
        </div>
        <div className="stat-item">
          <span className="stat-label">Team</span>
          <span className="stat-value">{members?.length || 0}</span>
        </div>
      </div>

      <div className="project-footer">
        <div className="progress-bar">
          <div
            className="progress-fill"
            style={{ width: `${completionRate}%` }}
          />
        </div>
      </div>
    </Link>
  );
};

export default ProjectCard;