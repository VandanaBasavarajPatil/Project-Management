// src/components/Sprints/SprintCard.js - Sprint Card Component

import React from 'react';
import { Link } from 'react-router-dom';
import Badge from '../Common/Badge';
import '../Sprints/Sprints.css';

const SprintCard = ({
  id,
  name,
  status,
  startDate,
  endDate,
  goal,
  issueCount,
  completedCount,
  velocity,
}) => {
  const progress = issueCount > 0 ? (completedCount / issueCount) * 100 : 0;
  const daysRemaining = Math.ceil(
    (new Date(endDate) - new Date()) / (1000 * 60 * 60 * 24)
  );

  return (
    <Link to={`/sprints/${id}`} className="sprint-card">
      <div className="sprint-header">
        <div className="sprint-title-section">
          <h3 className="sprint-name">{name}</h3>
          <Badge variant={status === 'active' ? 'success' : 'secondary'}>
            {status}
          </Badge>
        </div>
        <div className="sprint-goal">
          <p className="goal-text">{goal}</p>
        </div>
      </div>

      <div className="sprint-timeline">
        <span className="date-badge start-date">
          📅 {new Date(startDate).toLocaleDateString()}
        </span>
        <span className="date-badge end-date">
          📅 {new Date(endDate).toLocaleDateString()}
        </span>
      </div>

      <div className="sprint-metrics">
        <div className="metric-item">
          <span className="metric-label">Issues</span>
          <span className="metric-value">{completedCount}/{issueCount}</span>
        </div>
        <div className="metric-item">
          <span className="metric-label">Velocity</span>
          <span className="metric-value">{velocity} pts</span>
        </div>
        <div className="metric-item">
          <span className="metric-label">Days Left</span>
          <span className={`metric-value ${daysRemaining < 7 ? 'warning' : ''}`}>
            {daysRemaining > 0 ? daysRemaining : 'Done'}
          </span>
        </div>
      </div>

      <div className="sprint-progress">
        <div className="progress-bar">
          <div className="progress-fill" style={{ width: `${progress}%` }} />
        </div>
        <span className="progress-text">{Math.round(progress)}%</span>
      </div>
    </Link>
  );
};

export default SprintCard;