// src/pages/ProfilePage.js - User Profile Page
import React, { useEffect, useState } from 'react';
import { useAuth } from '../hooks/useAuth';
import '../components/Profile/Profile.css';

// Profile Avatar Upload Component
const AvatarUpload = ({ currentAvatar, onUpload }) => {
  const [uploading, setUploading] = useState(false);

  const handleFileChange = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append('avatar', file);

    try {
      setUploading(true);
      // In a real app, this would upload the file
      onUpload(URL.createObjectURL(file));
    } catch (err) {
      console.error('Error uploading avatar:', err);
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="avatar-upload">
      <div className="avatar-preview">
        <div className="avatar-large">
          {currentAvatar ? (
            <img src={currentAvatar} alt="User Avatar" />
          ) : (
            '👤'
          )}
        </div>
      </div>
      <label className="upload-btn">
        <input
          type="file"
          accept="image/*"
          onChange={handleFileChange}
          disabled={uploading}
          hidden
        />
        {uploading ? 'Uploading...' : '📸 Change Avatar'}
      </label>
    </div>
  );
};

// Profile Form Component
const ProfileForm = ({ user, onSave }) => {
  const [formData, setFormData] = useState({
    name: user?.name || '',
    email: user?.email || '',
    bio: user?.bio || '',
    phone: user?.phone || '',
    location: user?.location || '',
    timezone: user?.timezone || 'UTC',
  });
  const [loading, setLoading] = useState(false);
  const [saved, setSaved] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      setLoading(true);
      await onSave(formData);
      setSaved(true);
      setTimeout(() => setSaved(false), 3000);
    } catch (err) {
      console.error('Error saving profile:', err);
      alert('Failed to save profile');
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="profile-form">
      {saved && (
        <div className="success-message">
          <span>✓</span>
          <p>Profile updated successfully!</p>
        </div>
      )}

      <div className="form-group">
        <label>Full Name</label>
        <input
          type="text"
          name="name"
          value={formData.name}
          onChange={handleChange}
          className="form-input"
          required
        />
      </div>

      <div className="form-group">
        <label>Email Address</label>
        <input
          type="email"
          name="email"
          value={formData.email}
          onChange={handleChange}
          className="form-input"
          disabled
        />
        <small>Email cannot be changed</small>
      </div>

      <div className="form-group">
        <label>Bio</label>
        <textarea
          name="bio"
          value={formData.bio}
          onChange={handleChange}
          className="form-input"
          placeholder="Tell us about yourself..."
          rows="4"
        />
      </div>

      <div className="form-row">
        <div className="form-group">
          <label>Phone</label>
          <input
            type="tel"
            name="phone"
            value={formData.phone}
            onChange={handleChange}
            className="form-input"
            placeholder="+1 (555) 123-4567"
          />
        </div>

        <div className="form-group">
          <label>Location</label>
          <input
            type="text"
            name="location"
            value={formData.location}
            onChange={handleChange}
            className="form-input"
            placeholder="City, Country"
          />
        </div>
      </div>

      <div className="form-group">
        <label>Timezone</label>
        <select
          name="timezone"
          value={formData.timezone}
          onChange={handleChange}
          className="form-input"
        >
          <option value="UTC">UTC</option>
          <option value="EST">Eastern Standard Time</option>
          <option value="CST">Central Standard Time</option>
          <option value="MST">Mountain Standard Time</option>
          <option value="PST">Pacific Standard Time</option>
          <option value="GMT">Greenwich Mean Time</option>
          <option value="IST">Indian Standard Time</option>
        </select>
      </div>

      <button type="submit" disabled={loading} className="btn btn-primary">
        {loading ? 'Saving...' : 'Save Profile'}
      </button>
    </form>
  );
};

// Account Security Component
const AccountSecurity = () => {
  const { changePassword } = useAuth();
  const [showPasswordForm, setShowPasswordForm] = useState(false);
  const [passwordData, setPasswordData] = useState({
    oldPassword: '',
    newPassword: '',
    confirmPassword: '',
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState(false);

  const handlePasswordChange = (e) => {
    const { name, value } = e.target;
    setPasswordData(prev => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmitPassword = async (e) => {
    e.preventDefault();
    setError('');

    if (passwordData.newPassword !== passwordData.confirmPassword) {
      setError('Passwords do not match');
      return;
    }

    try {
      setLoading(true);
      const result = await changePassword(
        passwordData.oldPassword,
        passwordData.newPassword
      );

      if (result.success) {
        setSuccess(true);
        setPasswordData({
          oldPassword: '',
          newPassword: '',
          confirmPassword: '',
        });
        setTimeout(() => {
          setShowPasswordForm(false);
          setSuccess(false);
        }, 2000);
      } else {
        setError(result.error || 'Failed to change password');
      }
    } catch (err) {
      setError(err.message || 'An error occurred');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="account-security">
      <h3>Account Security</h3>

      {!showPasswordForm ? (
        <button
          onClick={() => setShowPasswordForm(true)}
          className="btn btn-secondary"
        >
          🔐 Change Password
        </button>
      ) : (
        <form onSubmit={handleSubmitPassword} className="password-form">
          {success && (
            <div className="success-message">
              <span>✓</span>
              <p>Password changed successfully!</p>
            </div>
          )}

          {error && (
            <div className="error-message">
              <span>⚠️</span>
              <p>{error}</p>
            </div>
          )}

          <div className="form-group">
            <label>Current Password</label>
            <input
              type="password"
              name="oldPassword"
              value={passwordData.oldPassword}
              onChange={handlePasswordChange}
              className="form-input"
              required
            />
          </div>

          <div className="form-group">
            <label>New Password</label>
            <input
              type="password"
              name="newPassword"
              value={passwordData.newPassword}
              onChange={handlePasswordChange}
              className="form-input"
              required
            />
          </div>

          <div className="form-group">
            <label>Confirm New Password</label>
            <input
              type="password"
              name="confirmPassword"
              value={passwordData.confirmPassword}
              onChange={handlePasswordChange}
              className="form-input"
              required
            />
          </div>

          <div className="button-group">
            <button type="submit" disabled={loading} className="btn btn-primary">
              {loading ? 'Updating...' : 'Update Password'}
            </button>
            <button
              type="button"
              onClick={() => setShowPasswordForm(false)}
              className="btn btn-secondary"
            >
              Cancel
            </button>
          </div>
        </form>
      )}
    </div>
  );
};

// Main Profile Page Component
const ProfilePage = () => {
  const { user, updateProfile } = useAuth();
  const [avatar, setAvatar] = useState(user?.avatar || null);

  if (!user) {
    return (
      <div className="profile-page">
        <div className="loading-state">
          <p>Loading profile...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="profile-page">
      {/* Page Header */}
      <div className="page-header">
        <div className="header-content">
          <h1>My Profile</h1>
          <p>Manage your personal information</p>
        </div>
      </div>

      <div className="profile-container">
        {/* Avatar Section */}
        <div className="profile-sidebar">
          <AvatarUpload
            currentAvatar={avatar}
            onUpload={setAvatar}
          />
          <div className="profile-meta">
            <p className="meta-item">
              <span className="label">Member Since</span>
              <span className="value">
                {new Date(user.created_at).toLocaleDateString()}
              </span>
            </p>
            <p className="meta-item">
              <span className="label">Status</span>
              <span className="status-badge active">Active</span>
            </p>
          </div>
        </div>

        {/* Profile Form Section */}
        <div className="profile-main">
          <ProfileForm user={user} onSave={updateProfile} />

          {/* Account Security */}
          <div className="security-section">
            <AccountSecurity />
          </div>

          {/* Sessions */}
          <div className="sessions-section">
            <h3>Active Sessions</h3>
            <div className="session-item">
              <div className="session-info">
                <p className="session-device">🖥️ Desktop - Chrome</p>
                <small>Last active: 2 minutes ago</small>
              </div>
              <button className="btn btn-sm btn-secondary">Sign Out</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ProfilePage;