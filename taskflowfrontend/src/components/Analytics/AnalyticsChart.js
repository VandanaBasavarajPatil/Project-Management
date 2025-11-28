// src/components/Analytics/AnalyticsChart.js - Analytics Chart Component

import React from 'react';
import '../Analytics/Analytics.css';

const AnalyticsChart = ({
  title,
  subtitle,
  chartType = 'bar',
  data,
  loading = false,
  error = null,
}) => {
  return (
    <div className="analytics-chart">
      <div className="chart-info">
        <div className="chart-titles">
          <h3 className="chart-title">{title}</h3>
          {subtitle && <p className="chart-subtitle">{subtitle}</p>}
        </div>
      </div>

      <div className="chart-wrapper">
        {loading && (
          <div className="chart-skeleton">
            <div className="skeleton-bar" />
            <div className="skeleton-bar" />
            <div className="skeleton-bar" />
          </div>
        )}

        {error && (
          <div className="chart-error">
            <p>⚠️ {error}</p>
          </div>
        )}

        {!loading && !error && (
          <div className="chart-display">
            {/* Chart placeholder - integrate with Chart.js */}
            <div className="chart-placeholder">
              <p>Chart Type: {chartType}</p>
              <small>Data points: {data?.length || 0}</small>
            </div>
          </div>
        )}
      </div>

      {!loading && !error && data && (
        <div className="chart-legend">
          {data.slice(0, 5).map((item, index) => (
            <div key={index} className="legend-item">
              <span className="legend-color" />
              <span className="legend-label">{item.label}</span>
              <span className="legend-value">{item.value}</span>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default AnalyticsChart;