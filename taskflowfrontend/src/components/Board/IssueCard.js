// src/components/Board/IssueCard.js - Kanban Issue Card Component

import React from 'react';
import Avatar from '../Common/Avatar';
import Badge from '../Common/Badge';
import '../Board/Board.css';

const IssueCard = ({ issue, onDragStart, onClick }) => {
  const getPriorityColor = (priority) => {
    const colors = {
      low: '#38A169',
      medium: '#F59E0B',
      high: '#ED8936',
      critical: '#EF4444',
    };
    return colors[priority] || '#6B7280';
  };

  return (
    <div
      className="issue-card"
      draggable
      onDragStart={onDragStart}
      onClick={onClick}
      role="button"
      tabIndex="0"
    >
      <div className="card-header">
        <span className="issue-key">{issue.key}</span>
        <span
          className="priority-dot"
          style={{ backgroundColor: getPriorityColor(issue.priority) }}
          title={issue.priority}
        />
      </div>

      <h4 className="card-title">{issue.title}</h4>

      <div className="card-meta">
        <Badge variant="secondary" size="sm">
          {issue.type}
        </Badge>
      </div>

      <div className="card-footer">
        {issue.assignee && (
          <Avatar
            name={issue.assignee.name}
            image={issue.assignee.avatar}
            size="sm"
          />
        )}
        {issue.labels && issue.labels.length > 0 && (
          <div className="card-labels">
            {issue.labels.slice(0, 2).map((label) => (
              <span key={label} className="label-tag">
                {label}
              </span>
            ))}
            {issue.labels.length > 2 && (
              <span className="label-more">+{issue.labels.length - 2}</span>
            )}
          </div>
        )}
      </div>
    </div>
  );
};

export default IssueCard;