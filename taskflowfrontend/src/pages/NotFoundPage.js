// src/pages/NotFoundPage.js - 404 Not Found Page

import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import '../components/Auth/Auth.css';

const NotFoundPage = () => {
  const navigate = useNavigate();

  return (
    <div className="not-found-page">
      <div className="not-found-container">
        <div className="not-found-content">
          <h1 className="not-found-title">404</h1>
          <h2>Page Not Found</h2>
          <p>
            Sorry, the page you're looking for doesn't exist or has been moved.
          </p>

          <div className="not-found-actions">
            <Link to="/" className="btn btn-primary">
              Go to Home
            </Link>
            <button
              onClick={() => navigate(-1)}
              className="btn btn-secondary"
            >
              Go Back
            </button>
          </div>

          <div className="not-found-help">
            <p>Need help? Check out our:</p>
            <ul>
              <li>
                <Link to="/dashboard">Dashboard</Link>
              </li>
              <li>
                <Link to="/projects">Projects</Link>
              </li>
              <li>
                <Link to="/issues">Issues</Link>
              </li>
              <li>
                <Link to="/help">Help Center</Link>
              </li>
            </ul>
          </div>
        </div>

        <div className="not-found-image">
          <svg viewBox="0 0 400 300" xmlns="http://www.w3.org/2000/svg">
            <rect width="400" height="300" fill="#f0f0f0"/>
            <text x="200" y="150" textAnchor="middle" fontSize="48" fill="#ccc" fontWeight="bold">
              404
            </text>
          </svg>
        </div>
      </div>
    </div>
  );
};

export default NotFoundPage;