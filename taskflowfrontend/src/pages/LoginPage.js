
frontend_src_pages_LoginPage.js
// src/pages/LoginPage.js - User Login Page

import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import '../components/Auth/Auth.css';

const LoginPage = () => {
  const navigate = useNavigate();
  const { login, error, isLoading } = useAuth();
  const [formData, setFormData] = useState({
    email: '',
    password: '',
  });
  const [formError, setFormError] = useState('');

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value,
    }));
    setFormError('');
  };

  const validateForm = () => {
    if (!formData.email.trim()) {
      setFormError('Email is required');
      return false;
    }
    if (!formData.email.includes('@')) {
      setFormError('Please enter a valid email');
      return false;
    }
    if (!formData.password) {
      setFormError('Password is required');
      return false;
    }
    if (formData.password.length < 6) {
      setFormError('Password must be at least 6 characters');
      return false;
    }
    return true;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setFormError('');

    if (!validateForm()) {
      return;
    }

    try {
      const result = await login(formData.email, formData.password);
      if (result.success) {
        navigate('/dashboard');
      } else {
        setFormError(result.error || 'Login failed');
      }
    } catch (err) {
      setFormError(err.message || 'An error occurred');
    }
  };

  return (
    <div className="auth-page">
      <div className="auth-container">
        <div className="auth-box">
          <div className="auth-header">
            <h1>TaskFlow</h1>
            <h2>Sign In</h2>
            <p>Welcome back! Please login to your account</p>
          </div>

          <form onSubmit={handleSubmit} className="auth-form">
            {/* Error Messages */}
            {(formError || error) && (
              <div className="error-message">
                <span>⚠️</span>
                <p>{formError || error}</p>
              </div>
            )}

            {/* Email Field */}
            <div className="form-group">
              <label htmlFor="email">Email Address</label>
              <input
                type="email"
                id="email"
                name="email"
                value={formData.email}
                onChange={handleChange}
                placeholder="your@email.com"
                disabled={isLoading}
                required
              />
            </div>

            {/* Password Field */}
            <div className="form-group">
              <label htmlFor="password">Password</label>
              <input
                type="password"
                id="password"
                name="password"
                value={formData.password}
                onChange={handleChange}
                placeholder="••••••••"
                disabled={isLoading}
                required
              />
            </div>

            {/* Remember Me & Forgot Password */}
            <div className="form-options">
              <label className="checkbox">
                <input type="checkbox" />
                <span>Remember me</span>
              </label>
              <Link to="/forgot-password" className="link">
                Forgot password?
              </Link>
            </div>

            {/* Submit Button */}
            <button
              type="submit"
              className="btn btn-primary btn-block"
              disabled={isLoading}
            >
              {isLoading ? (
                <>
                  <span className="spinner-small"></span>
                  Signing in...
                </>
              ) : (
                'Sign In'
              )}
            </button>
          </form>

          {/* Divider */}
          <div className="form-divider">
            <span>or</span>
          </div>

          {/* Social Login Options */}
          <div className="social-login">
            <button className="btn btn-social" disabled={isLoading}>
              <span>🔵</span> Sign in with Google
            </button>
            <button className="btn btn-social" disabled={isLoading}>
              <span>🔘</span> Sign in with GitHub
            </button>
          </div>

          {/* Sign Up Link */}
          <div className="auth-footer">
            <p>
              Don't have an account?{' '}
              <Link to="/register" className="link">
                Create one
              </Link>
            </p>
          </div>
        </div>

        {/* Right Side Info */}
        <div className="auth-side">
          <div className="side-content">
            <h3>Welcome to TaskFlow</h3>
            <p>Your all-in-one project management solution</p>
            <ul className="side-features">
              <li>✓ Easy project management</li>
              <li>✓ Track issues and tasks</li>
              <li>✓ Collaborate with your team</li>
              <li>✓ Real-time analytics</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default LoginPage;