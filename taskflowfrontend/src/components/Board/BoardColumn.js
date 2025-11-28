// src/components/Board/BoardColumn.js - Kanban Board Column Component

import React from 'react';
import IssueCard from './IssueCard';
import '../Board/Board.css';

const BoardColumn = ({
  status,
  title,
  issues,
  onDragOver,
  onDrop,
  onIssueClick,
}) => {
  return (
    <div
      className="board-column"
      onDragOver={onDragOver}
      onDrop={(e) => onDrop(e, status)}
    >
      <div className="column-header">
        <h3 className="column-title">{title}</h3>
        <span className="column-count">{issues?.length || 0}</span>
      </div>

      <div className="column-content">
        {issues && issues.length > 0 ? (
          <div className="issues-container">
            {issues.map((issue) => (
              <IssueCard
                key={issue.id}
                issue={issue}
                onDragStart={(e) => {
                  e.dataTransfer.effectAllowed = 'move';
                  e.dataTransfer.setData('issueId', issue.id);
                  e.dataTransfer.setData('sourceStatus', status);
                }}
                onClick={() => onIssueClick(issue)}
              />
            ))}
          </div>
        ) : (
          <div className="empty-column">
            <p>No issues</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default BoardColumn;