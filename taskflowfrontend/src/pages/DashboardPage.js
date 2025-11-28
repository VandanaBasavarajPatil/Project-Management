// src/pages/DashboardPage.js - Main Dashboard Page Component

import React, { useEffect, useState } from 'react';
import apiClient from '../api/client';
import { useAuth } from '../hooks/useAuth';
import '../components/Dashboard/Dashboard.css';

// Sub-components
const QuickStats = ({ stats }) => (
  <div className="quick-stats">
    <div className="stat-card">
      <h3>Total Issues</h3>
      <p className="stat-value">{stats.total_issues}</p>
      <span className="stat-badge positive">{stats.closed_issues} closed</span>
    </div>
    <div className="stat-card">
      <h3>Team Members</h3>
      <p className="stat-value">{stats.total_members}</p>
      <span className="stat-badge">{stats.active_members} active</span>
    </div>
    <div className="stat-card">
      <h3>Avg Resolution</h3>
      <p className="stat-value">{stats.average_resolution_time}h</p>
      <span className="stat-badge">Average time</span>
    </div>
    <div className="stat-card">
      <h3>Defect Rate</h3>
      <p className="stat-value">{stats.defect_rate}%</p>
      <span className="stat-badge">Quality metric</span>
    </div>
  </div>
);

const TrendsChart = ({ data }) => (
  <div className="chart-container">
    <h3>Issue Trends (Last 30 Days)</h3>
    <table className="trend-table">
      <thead>
        <tr>
          <th>Date</th>
          <th>Created</th>
          <th>Closed</th>
        </tr>
      </thead>
      <tbody>
        {data.slice(0, 10).map((item, idx) => (
          <tr key={idx}>
            <td>{item.date}</td>
            <td className="positive">{item.created}</td>
            <td className="success">{item.closed}</td>
          </tr>
        ))}
      </tbody>
    </table>
  </div>
);

const RecentActivity = () => (
  <div className="recent-activity">
    <h3>Recent Activity</h3>
    <div className="activity-list">
      <div className="activity-item">
        <div className="activity-avatar">👤</div>
        <div className="activity-content">
          <p className="activity-title">New issue created</p>
          <p className="activity-time">2 hours ago</p>
        </div>
      </div>
      <div className="activity-item">
        <div className="activity-avatar">✅</div>
        <div className="activity-content">
          <p className="activity-title">Issue resolved</p>
          <p className="activity-time">4 hours ago</p>
        </div>
      </div>
      <div className="activity-item">
        <div className="activity-avatar">💬</div>
        <div className="activity-content">
          <p className="activity-title">Comment added</p>
          <p className="activity-time">1 day ago</p>
        </div>
      </div>
    </div>
  </div>
);

const DashboardPage = () => {
  const { user } = useAuth();
  const [stats, setStats] = useState(null);
  const [trends, setTrends] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      setLoading(true);
      
      // Fetch project stats
      const statsResponse = await apiClient.get('/projects/1/analytics/project/');
      setStats(statsResponse.data);

      // Fetch trends
      const trendsResponse = await apiClient.get('/projects/1/analytics/trends/');
      setTrends(trendsResponse.data.trends || []);

      setError(null);
    } catch (err) {
      console.error('Error fetching dashboard data:', err);
      setError('Failed to load dashboard data');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="dashboard-page">
        <div className="loading-skeleton">
          <p>Loading dashboard...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="dashboard-page">
        <div className="error-message">
          <p>{error}</p>
          <button onClick={fetchDashboardData}>Retry</button>
        </div>
      </div>
    );
  }

  return (
    <div className="dashboard-page">
      <div className="dashboard-header">
        <h1>Welcome, {user?.name || 'User'}! 👋</h1>
        <p>Here's your project overview for today</p>
      </div>

      {stats && <QuickStats stats={stats} />}

      <div className="dashboard-grid">
        {trends.length > 0 && <TrendsChart data={trends} />}
        <RecentActivity />
      </div>
    </div>
  );
};

export default DashboardPage;