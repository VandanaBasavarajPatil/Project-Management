
frontend_src_pages_HomePage.js
// src/pages/HomePage.js - Landing Page

import React from 'react';
import { Link } from 'react-router-dom';
import '../components/Auth/Auth.css';

const HomePage = () => {
  return (
    <div className="home-page">
      <div className="home-container">
        {/* Header Section */}
        <header className="home-header">
          <div className="logo-section">
            <h1>TaskFlow</h1>
            <p>Professional Project Management & Issue Tracking</p>
          </div>
          <nav className="home-nav">
            <Link to="/login" className="nav-link">Login</Link>
            <Link to="/register" className="nav-link nav-link-primary">Get Started</Link>
          </nav>
        </header>

        {/* Hero Section */}
        <section className="hero-section">
          <div className="hero-content">
            <h2>Manage Your Projects with Ease</h2>
            <p>
              TaskFlow is a comprehensive project management and issue tracking solution 
              designed for teams of all sizes. Streamline your workflow, improve collaboration, 
              and deliver projects on time.
            </p>
            <div className="hero-buttons">
              <Link to="/register" className="btn btn-primary btn-large">
                Start Free Trial
              </Link>
              <Link to="/login" className="btn btn-secondary btn-large">
                Sign In
              </Link>
            </div>
          </div>
          <div className="hero-image">
            <div className="placeholder-image">
              <svg viewBox="0 0 400 300" xmlns="http://www.w3.org/2000/svg">
                <rect width="400" height="300" fill="#f0f0f0"/>
                <text x="200" y="150" textAnchor="middle" fontSize="24" fill="#999">
                  Project Management Dashboard
                </text>
              </svg>
            </div>
          </div>
        </section>

        {/* Features Section */}
        <section className="features-section">
          <h3>Key Features</h3>
          <div className="features-grid">
            <div className="feature-card">
              <div className="feature-icon">📋</div>
              <h4>Issue Tracking</h4>
              <p>Create, track, and manage issues with full control over priority, status, and assignments.</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">📊</div>
              <h4>Sprint Planning</h4>
              <p>Plan sprints effectively with backlog management, burndown charts, and velocity tracking.</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🎯</div>
              <h4>Kanban Board</h4>
              <p>Visualize your workflow with drag-and-drop Kanban board with customizable columns.</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">📈</div>
              <h4>Analytics</h4>
              <p>Get insights into team productivity, project health, and performance metrics.</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">👥</div>
              <h4>Team Collaboration</h4>
              <p>Work seamlessly with your team with comments, attachments, and activity logs.</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🔔</div>
              <h4>Notifications</h4>
              <p>Stay informed with real-time notifications and customizable email alerts.</p>
            </div>
          </div>
        </section>

        {/* Benefits Section */}
        <section className="benefits-section">
          <h3>Why Choose TaskFlow?</h3>
          <ul className="benefits-list">
            <li>✓ Easy to use with intuitive interface</li>
            <li>✓ Powerful analytics and reporting</li>
            <li>✓ Real-time collaboration features</li>
            <li>✓ Flexible project management</li>
            <li>✓ Comprehensive role-based access</li>
            <li>✓ Scalable for teams of any size</li>
          </ul>
        </section>

        {/* CTA Section */}
        <section className="cta-section">
          <h3>Ready to get started?</h3>
          <p>Join thousands of teams managing their projects with TaskFlow</p>
          <Link to="/register" className="btn btn-primary btn-large">
            Create Free Account
          </Link>
        </section>

        {/* Footer */}
        <footer className="home-footer">
          <p>&copy; 2025 TaskFlow. All rights reserved.</p>
          <nav className="footer-links">
            <a href="#privacy">Privacy Policy</a>
            <a href="#terms">Terms of Service</a>
            <a href="#contact">Contact Us</a>
          </nav>
        </footer>
      </div>
    </div>
  );
};

export default HomePage;