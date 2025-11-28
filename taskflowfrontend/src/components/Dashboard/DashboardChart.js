// src/components/Dashboard/DashboardChart.js - Dashboard Chart Component

import React from 'react';
import '../Dashboard/Dashboard.css';

const DashboardChart = ({
  title,
  type = 'line',
  data,
  loading = false,
  error = null,
}) => {
  return (
    <div className="dashboard-chart">
      <div className="chart-header">
        <h3 className="chart-title">{title}</h3>
      </div>

      <div className="chart-body">
        {loading && (
          <div className="chart-loading">
            <p>Loading chart...</p>
          </div>
        )}

        {error && (
          <div className="chart-error">
            <p>⚠️ {error}</p>
          </div>
        )}

        {!loading && !error && (
          <div className="chart-container">
            {/* Chart will be rendered by Chart.js or similar library */}
            <div className="chart-placeholder">
              <p>Chart: {type}</p>
              <small>{data?.length} data points</small>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default DashboardChart;