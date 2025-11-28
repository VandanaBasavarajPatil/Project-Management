// src/components/Analytics/MetricsGrid.js - Analytics Metrics Grid

import React from 'react';
import '../Analytics/Analytics.css';

const MetricsGrid = ({ metrics, loading = false }) => {
  return (
    <div className="metrics-grid">
      {loading ? (
        Array(4)
          .fill(0)
          .map((_, i) => (
            <div key={i} className="metric-card skeleton">
              <div className="metric-label skeleton-text" />
              <div className="metric-value skeleton-text" />
            </div>
          ))
      ) : metrics && metrics.length > 0 ? (
        metrics.map((metric, index) => (
          <div key={index} className={`metric-card metric-card-${metric.type}`}>
            <div className="metric-header">
              <span className="metric-icon">{metric.icon}</span>
              <h4 className="metric-label">{metric.label}</h4>
            </div>
            <div className="metric-body">
              <div className="metric-value">{metric.value}</div>
              {metric.change && (
                <div className={`metric-change change-${metric.changeType}`}>
                  <span className="change-icon">
                    {metric.changeType === 'positive' ? '↑' : '↓'}
                  </span>
                  <span className="change-text">{metric.change}</span>
                </div>
              )}
            </div>
          </div>
        ))
      ) : (
        <div className="no-metrics">
          <p>No metrics available</p>
        </div>
      )}
    </div>
  );
};

export default MetricsGrid;