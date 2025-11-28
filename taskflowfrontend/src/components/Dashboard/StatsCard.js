// src/components/Dashboard/StatsCard.js - Dashboard Statistics Card

import React from 'react';
import '../Dashboard/Dashboard.css';

const StatsCard = ({
  title,
  value,
  icon,
  trend,
  trendType = 'positive',
  color = 'primary',
}) => {
  return (
    <div className={`stats-card stats-card-${color}`}>
      <div className="stats-header">
        <h3 className="stats-title">{title}</h3>
        {icon && <span className="stats-icon">{icon}</span>}
      </div>

      <div className="stats-content">
        <div className="stats-value">{value}</div>
        {trend && (
          <div className={`stats-trend trend-${trendType}`}>
            <span className="trend-icon">
              {trendType === 'positive' ? '↑' : '↓'}
            </span>
            <span className="trend-text">{trend}</span>
          </div>
        )}
      </div>
    </div>
  );
};

export default StatsCard;