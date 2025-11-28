// src/components/Common/EmptyState.js - Empty State Component

import React from 'react';
import '../Common/Common.css';

const EmptyState = ({
  icon = '📭',
  title = 'No data found',
  description = 'There is no data to display',
  action = null,
  actionText = 'Get Started',
  className = '',
}) => {
  const emptyStateClass = `empty-state ${className}`;

  return (
    <div className={emptyStateClass}>
      <div className="empty-state-icon">{icon}</div>
      <h3 className="empty-state-title">{title}</h3>
      <p className="empty-state-description">{description}</p>
      {action && (
        <button onClick={action} className="btn btn-primary">
          {actionText}
        </button>
      )}
    </div>
  );
};

export default EmptyState;