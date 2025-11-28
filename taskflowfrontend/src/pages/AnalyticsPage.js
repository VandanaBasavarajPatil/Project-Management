// src/pages/AnalyticsPage.js - Analytics Dashboard Page

import React, { useEffect, useState } from 'react';
import apiClient from '../api/client';
import '../components/Analytics/Analytics.css';

// Metrics Card Component
const MetricsCard = ({ title, value, change, icon, color }) => (
  <div className={`metrics-card ${color}`}>
    <div className="metrics-header">
      <h3>{title}</h3>
      <span className="metrics-icon">{icon}</span>
    </div>
    <div className="metrics-value">{value}</div>
    {change && (
      <div className={`metrics-change ${change > 0 ? 'positive' : 'negative'}`}>
        {change > 0 ? '↑' : '↓'} {Math.abs(change)}% from last period
      </div>
    )}
  </div>
);

// Simple Bar Chart Component
const SimpleChart = ({ data, title }) => (
  <div className="chart-container">
    <h3>{title}</h3>
    <div className="chart">
      {data?.map((item, idx) => (
        <div key={idx} className="chart-item">
          <div className="chart-bar-wrapper">
            <div
              className="chart-bar"
              style={{
                height: `${(item.value / Math.max(...data.map(d => d.value))) * 100}%`,
              }}
            ></div>
          </div>
          <span className="chart-label">{item.label}</span>
        </div>
      ))}
    </div>
  </div>
);

// Suggestions Component
const SuggestionsPanel = ({ suggestions }) => (
  <div className="suggestions-panel">
    <h3>AI Suggestions</h3>
    <div className="suggestions-list">
      {suggestions?.map((suggestion, idx) => (
        <div key={idx} className={`suggestion-item ${suggestion.priority?.toLowerCase()}`}>
          <div className="suggestion-header">
            <span className="suggestion-icon">💡</span>
            <span className="suggestion-title">{suggestion.title}</span>
            <span className={`priority-badge ${suggestion.priority?.toLowerCase()}`}>
              {suggestion.priority}
            </span>
          </div>
          <p className="suggestion-description">{suggestion.description}</p>
          {suggestion.recommended_action && (
            <p className="suggestion-action">
              <strong>Recommended:</strong> {suggestion.recommended_action}
            </p>
          )}
          <div className="suggestion-actions">
            <button className="btn btn-sm">Mark as Read</button>
            <button className="btn btn-secondary btn-sm">Action</button>
          </div>
        </div>
      ))}
    </div>
  </div>
);

// Main Analytics Page Component
const AnalyticsPage = () => {
  const [analytics, setAnalytics] = useState(null);
  const [suggestions, setSuggestions] = useState([]);
  const [trends, setTrends] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchAnalyticsData();
  }, []);

  const fetchAnalyticsData = async () => {
    try {
      setLoading(true);
      setError(null);

      // Fetch project analytics
      const analyticsResponse = await apiClient.get('/analytics/project/');
      setAnalytics(analyticsResponse.data);

      // Fetch suggestions
      const suggestionsResponse = await apiClient.get('/analytics/suggestions/');
      setSuggestions(suggestionsResponse.data.results || suggestionsResponse.data);

      // Fetch trends
      const trendsResponse = await apiClient.get('/analytics/trends/');
      setTrends(trendsResponse.data.trends || []);
    } catch (err) {
      console.error('Error fetching analytics:', err);
      setError('Failed to load analytics data');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="analytics-page">
        <div className="loading-state">
          <div className="loading-spinner"></div>
          <p>Loading analytics...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="analytics-page">
      {/* Page Header */}
      <div className="page-header">
        <div className="header-content">
          <h1>Analytics</h1>
          <p>Project insights and performance metrics</p>
        </div>
        <button onClick={fetchAnalyticsData} className="btn btn-secondary">
          🔄 Refresh
        </button>
      </div>

      {/* Error Message */}
      {error && (
        <div className="error-message">
          <span>⚠️</span>
          <p>{error}</p>
          <button onClick={fetchAnalyticsData} className="link">Retry</button>
        </div>
      )}

      {/* Key Metrics */}
      <div className="metrics-grid">
        <MetricsCard
          title="Total Issues"
          value={analytics?.total_issues || 0}
          change={5}
          icon="📋"
          color="blue"
        />
        <MetricsCard
          title="Closed Issues"
          value={analytics?.closed_issues || 0}
          change={12}
          icon="✅"
          color="green"
        />
        <MetricsCard
          title="Avg Resolution"
          value={`${analytics?.average_resolution_time || 0}h`}
          change={-8}
          icon="⏱️"
          color="orange"
        />
        <MetricsCard
          title="Team Members"
          value={analytics?.total_members || 0}
          change={0}
          icon="👥"
          color="purple"
        />
        <MetricsCard
          title="Defect Rate"
          value={`${analytics?.defect_rate || 0}%`}
          change={-2}
          icon="🐛"
          color="red"
        />
        <MetricsCard
          title="Velocity"
          value={analytics?.average_velocity || 0}
          change={3}
          icon="🚀"
          color="teal"
        />
      </div>

      {/* Charts Section */}
      <div className="charts-section">
        <div className="charts-grid">
          {/* Issue Distribution Chart */}
          <SimpleChart
            data={[
              { label: 'Open', value: analytics?.total_issues - analytics?.closed_issues || 0 },
              { label: 'Closed', value: analytics?.closed_issues || 0 },
            ]}
            title="Issue Status Distribution"
          />

          {/* Trends Chart */}
          {trends.length > 0 && (
            <SimpleChart
              data={trends.slice(0, 7).map(t => ({
                label: t.date?.split('-')[2] || 'N/A',
                value: t.created || 0,
              }))}
              title="Issues Created (Last 7 Days)"
            />
          )}
        </div>
      </div>

      {/* Suggestions */}
      {suggestions.length > 0 && (
        <SuggestionsPanel suggestions={suggestions} />
      )}

      {/* Detailed Metrics Table */}
      <div className="metrics-table-section">
        <h3>Detailed Metrics</h3>
        <table className="metrics-table">
          <thead>
            <tr>
              <th>Metric</th>
              <th>Value</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>Total Issues</td>
              <td>{analytics?.total_issues || 0}</td>
              <td>
                <span className="badge">Active Tracking</span>
              </td>
            </tr>
            <tr>
              <td>Closure Rate</td>
              <td>
                {analytics?.total_issues > 0
                  ? Math.round((analytics?.closed_issues / analytics?.total_issues) * 100)
                  : 0}
                %
              </td>
              <td>
                <span className="badge success">Good</span>
              </td>
            </tr>
            <tr>
              <td>Average Resolution Time</td>
              <td>{analytics?.average_resolution_time || 0} hours</td>
              <td>
                <span className="badge">Normal</span>
              </td>
            </tr>
            <tr>
              <td>Defect Rate</td>
              <td>{analytics?.defect_rate || 0}%</td>
              <td>
                <span className="badge warning">Monitor</span>
              </td>
            </tr>
            <tr>
              <td>Sprint Velocity</td>
              <td>{analytics?.average_velocity || 0} points</td>
              <td>
                <span className="badge">Stable</span>
              </td>
            </tr>
            <tr>
              <td>Active Team Members</td>
              <td>{analytics?.active_members || 0} of {analytics?.total_members || 0}</td>
              <td>
                <span className="badge success">Engaged</span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default AnalyticsPage;