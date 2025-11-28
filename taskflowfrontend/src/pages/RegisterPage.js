// src/pages/RegisterPage.js - User Registration Page

import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import '../components/Auth/Auth.css';

const RegisterPage = () => {
  const navigate = useNavigate();
  const { register, error, isLoading } = useAuth();
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    password: '',
    confirmPassword: '',
  });
  const [formError, setFormError] = useState('');
  const [agreedToTerms, setAgreedToTerms] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value,
    }));
    setFormError('');
  };

  const validateForm = () => {
    if (!formData.name.trim()) {
      setFormError('Full name is required');
      return false;
    }
    if (formData.name.trim().length < 2) {
      setFormError('Name must be at least 2 characters');
      return false;
    }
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
    if (formData.password.length < 8) {
      setFormError('Password must be at least 8 characters');
      return false;
    }
    if (formData.password !== formData.confirmPassword) {
      setFormError('Passwords do not match');
      return false;
    }
    if (!agreedToTerms) {
      setFormError('You must agree to the Terms & Conditions');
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
      const result = await register(
        formData.email,
        formData.password,
        formData.name
      );
      if (result.success) {
        navigate('/dashboard');
      } else {
        setFormError(result.error || 'Registration failed');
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
            <h2>Create Account</h2>
            <p>Join thousands of teams managing projects efficiently</p>
          </div>

          <form onSubmit={handleSubmit} className="auth-form">
            {/* Error Messages */}
            {(formError || error) && (
              <div className="error-message">
                <span>⚠️</span>
                <p>{formError || error}</p>
              </div>
            )}

            {/* Name Field */}
            <div className="form-group">
              <label htmlFor="name">Full Name</label>
              <input
                type="text"
                id="name"
                name="name"
                value={formData.name}
                onChange={handleChange}
                placeholder="John Doe"
                disabled={isLoading}
                required
              />
            </div>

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
              <small>Minimum 8 characters</small>
            </div>

            {/* Confirm Password Field */}
            <div className="form-group">
              <label htmlFor="confirmPassword">Confirm Password</label>
              <input
                type="password"
                id="confirmPassword"
                name="confirmPassword"
                value={formData.confirmPassword}
                onChange={handleChange}
                placeholder="••••••••"
                disabled={isLoading}
                required
              />
            </div>

            {/* Terms & Conditions */}
            <div className="form-group">
              <label className="checkbox">
                <input
                  type="checkbox"
                  checked={agreedToTerms}
                  onChange={(e) => setAgreedToTerms(e.target.checked)}
                  disabled={isLoading}
                />
                <span>
                  I agree to the{' '}
                  <Link to="/terms" className="link">
                    Terms & Conditions
                  </Link>{' '}
                  and{' '}
                  <Link to="/privacy" className="link">
                    Privacy Policy
                  </Link>
                </span>
              </label>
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
                  Creating account...
                </>
              ) : (
                'Create Account'
              )}
            </button>
          </form>

          {/* Divider */}
          <div className="form-divider">
            <span>or</span>
          </div>

          {/* Social Sign Up Options */}
          <div className="social-login">
            <button className="btn btn-social" disabled={isLoading}>
              <span>🔵</span> Sign up with Google
            </button>
            <button className="btn btn-social" disabled={isLoading}>
              <span>🔘</span> Sign up with GitHub
            </button>
          </div>

          {/* Sign In Link */}
          <div className="auth-footer">
            <p>
              Already have an account?{' '}
              <Link to="/login" className="link">
                Sign in
              </Link>
            </p>
          </div>
        </div>

        {/* Right Side Info */}
        <div className="auth-side">
          <div className="side-content">
            <h3>Get Started with TaskFlow</h3>
            <p>Sign up today and start managing your projects like a pro</p>
            <ul className="side-features">
              <li>✓ No credit card required</li>
              <li>✓ Free for up to 5 projects</li>
              <li>✓ Unlimited team members</li>
              <li>✓ Instant access to all features</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default RegisterPage;