// src/App.js - Main Application Component with Routing

import React, { useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider } from './context/AuthContext';
import { useAuth } from './hooks/useAuth';

// Pages
import HomePage from './pages/HomePage';
import LoginPage from './pages/LoginPage';
import RegisterPage from './pages/RegisterPage';
import DashboardPage from './pages/DashboardPage';
import ProjectsPage from './pages/ProjectsPage';
import ProjectDetailPage from './pages/ProjectDetailPage';
import IssuesPage from './pages/IssuesPage';
import IssueDetailPage from './pages/IssueDetailPage';
import SprintsPage from './pages/SprintsPage';
import BoardPage from './pages/BoardPage';
import AnalyticsPage from './pages/AnalyticsPage';
import NotificationsPage from './pages/NotificationsPage';
import SettingsPage from './pages/SettingsPage';
import ProfilePage from './pages/ProfilePage';
import NotFoundPage from './pages/NotFoundPage';

// Components
import MainLayout from './components/Layout/MainLayout';
import ProtectedRoute from './components/Auth/ProtectedRoute';

import './App.css';

// Protected Route Component
const ProtectedRouteWrapper = ({ children }) => {
  const { isAuthenticated, isLoading } = useAuth();

  if (isLoading) {
    return (
      <div className="app-loading">
        <div className="loading-spinner"></div>
        <p>Loading...</p>
      </div>
    );
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }

  return <MainLayout>{children}</MainLayout>;
};

// App Routes
const AppRoutes = () => {
  const { isAuthenticated, isLoading } = useAuth();

  if (isLoading) {
    return (
      <div className="app-loading">
        <div className="loading-spinner"></div>
        <p>Loading...</p>
      </div>
    );
  }

  return (
    <Routes>
      {/* Public Routes */}
      <Route path="/" element={isAuthenticated ? <Navigate to="/dashboard" /> : <HomePage />} />
      <Route path="/login" element={isAuthenticated ? <Navigate to="/dashboard" /> : <LoginPage />} />
      <Route path="/register" element={isAuthenticated ? <Navigate to="/dashboard" /> : <RegisterPage />} />

      {/* Protected Routes */}
      <Route
        path="/dashboard"
        element={
          <ProtectedRouteWrapper>
            <DashboardPage />
          </ProtectedRouteWrapper>
        }
      />
      <Route
        path="/projects"
        element={
          <ProtectedRouteWrapper>
            <ProjectsPage />
          </ProtectedRouteWrapper>
        }
      />
      <Route
        path="/projects/:id"
        element={
          <ProtectedRouteWrapper>
            <ProjectDetailPage />
          </ProtectedRouteWrapper>
        }
      />
      <Route
        path="/issues"
        element={
          <ProtectedRouteWrapper>
            <IssuesPage />
          </ProtectedRouteWrapper>
        }
      />
      <Route
        path="/issues/:id"
        element={
          <ProtectedRouteWrapper>
            <IssueDetailPage />
          </ProtectedRouteWrapper>
        }
      />
      <Route
        path="/sprints"
        element={
          <ProtectedRouteWrapper>
            <SprintsPage />
          </ProtectedRouteWrapper>
        }
      />
      <Route
        path="/board"
        element={
          <ProtectedRouteWrapper>
            <BoardPage />
          </ProtectedRouteWrapper>
        }
      />
      <Route
        path="/analytics"
        element={
          <ProtectedRouteWrapper>
            <AnalyticsPage />
          </ProtectedRouteWrapper>
        }
      />
      <Route
        path="/notifications"
        element={
          <ProtectedRouteWrapper>
            <NotificationsPage />
          </ProtectedRouteWrapper>
        }
      />
      <Route
        path="/settings"
        element={
          <ProtectedRouteWrapper>
            <SettingsPage />
          </ProtectedRouteWrapper>
        }
      />
      <Route
        path="/profile"
        element={
          <ProtectedRouteWrapper>
            <ProfilePage />
          </ProtectedRouteWrapper>
        }
      />

      {/* 404 Not Found */}
      <Route path="*" element={<NotFoundPage />} />
    </Routes>
  );
};

// Main App Component
const App = () => {
  return (
    <Router>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </Router>
  );
};

export default App;