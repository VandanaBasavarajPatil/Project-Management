// src/pages/SettingsPage.js - Application Settings Page

import React, { useEffect, useState } from 'react';
import apiClient from '../api/client';
import '../components/Settings/Settings.css';

// Settings Section Component
const SettingsSection = ({ title, description, children }) => (
  <div className="settings-section">
    <div className="section-header">
      <h3>{title}</h3>
      <p className="section-description">{description}</p>
    </div>
    <div className="section-content">
      {children}
    </div>
  </div>
);

// Settings Page Component
const SettingsPage = () => {
  const [settings, setSettings] = useState({
    theme: 'light',
    language: 'en',
    timezone: 'UTC',
    emailNotifications: true,
    pushNotifications: false,
    dailyDigest: true,
    weeklyReport: true,
    privacyLevel: 'private',
    autoSave: true,
  });
  const [saved, setSaved] = useState(false);
  const [loading, setLoading] = useState(false);

  const handleSettingChange = (key, value) => {
    setSettings(prev => ({
      ...prev,
      [key]: value,
    }));
    setSaved(false);
  };

  const handleSaveSettings = async () => {
    try {
      setLoading(true);
      await apiClient.put('/notifications/preferences/', {
        email_notifications: settings.emailNotifications,
        push_notifications: settings.pushNotifications,
        daily_digest: settings.dailyDigest,
        weekly_report: settings.weeklyReport,
      });
      setSaved(true);
      setTimeout(() => setSaved(false), 3000);
    } catch (err) {
      console.error('Error saving settings:', err);
      alert('Failed to save settings');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="settings-page">
      {/* Page Header */}
      <div className="page-header">
        <div className="header-content">
          <h1>Settings</h1>
          <p>Customize your application preferences</p>
        </div>
      </div>

      {/* Saved Message */}
      {saved && (
        <div className="success-message">
          <span>✓</span>
          <p>Settings saved successfully!</p>
        </div>
      )}

      <div className="settings-container">
        {/* Appearance Settings */}
        <SettingsSection
          title="Appearance"
          description="Customize how TaskFlow looks and feels"
        >
          <div className="setting-item">
            <div className="setting-label">
              <label>Theme</label>
              <small>Choose your preferred color scheme</small>
            </div>
            <select
              value={settings.theme}
              onChange={(e) => handleSettingChange('theme', e.target.value)}
              className="setting-select"
            >
              <option value="light">Light Mode</option>
              <option value="dark">Dark Mode</option>
              <option value="auto">System Default</option>
            </select>
          </div>

          <div className="setting-item">
            <div className="setting-label">
              <label>Language</label>
              <small>Select your preferred language</small>
            </div>
            <select
              value={settings.language}
              onChange={(e) => handleSettingChange('language', e.target.value)}
              className="setting-select"
            >
              <option value="en">English</option>
              <option value="es">Spanish</option>
              <option value="fr">French</option>
              <option value="de">German</option>
              <option value="ja">Japanese</option>
              <option value="zh">Chinese</option>
            </select>
          </div>

          <div className="setting-item">
            <div className="setting-label">
              <label>Timezone</label>
              <small>Set your local timezone</small>
            </div>
            <select
              value={settings.timezone}
              onChange={(e) => handleSettingChange('timezone', e.target.value)}
              className="setting-select"
            >
              <option value="UTC">UTC</option>
              <option value="EST">Eastern Standard Time (EST)</option>
              <option value="CST">Central Standard Time (CST)</option>
              <option value="MST">Mountain Standard Time (MST)</option>
              <option value="PST">Pacific Standard Time (PST)</option>
              <option value="GMT">Greenwich Mean Time (GMT)</option>
              <option value="IST">Indian Standard Time (IST)</option>
            </select>
          </div>
        </SettingsSection>

        {/* Notification Settings */}
        <SettingsSection
          title="Notifications"
          description="Control how and when you receive notifications"
        >
          <div className="setting-item toggle">
            <div className="setting-label">
              <label>Email Notifications</label>
              <small>Receive updates via email</small>
            </div>
            <label className="toggle-switch">
              <input
                type="checkbox"
                checked={settings.emailNotifications}
                onChange={(e) =>
                  handleSettingChange('emailNotifications', e.target.checked)
                }
              />
              <span className="slider"></span>
            </label>
          </div>

          <div className="setting-item toggle">
            <div className="setting-label">
              <label>Push Notifications</label>
              <small>Receive browser push notifications</small>
            </div>
            <label className="toggle-switch">
              <input
                type="checkbox"
                checked={settings.pushNotifications}
                onChange={(e) =>
                  handleSettingChange('pushNotifications', e.target.checked)
                }
              />
              <span className="slider"></span>
            </label>
          </div>

          <div className="setting-item toggle">
            <div className="setting-label">
              <label>Daily Digest</label>
              <small>Receive a daily summary of activities</small>
            </div>
            <label className="toggle-switch">
              <input
                type="checkbox"
                checked={settings.dailyDigest}
                onChange={(e) =>
                  handleSettingChange('dailyDigest', e.target.checked)
                }
              />
              <span className="slider"></span>
            </label>
          </div>

          <div className="setting-item toggle">
            <div className="setting-label">
              <label>Weekly Report</label>
              <small>Receive a weekly performance report</small>
            </div>
            <label className="toggle-switch">
              <input
                type="checkbox"
                checked={settings.weeklyReport}
                onChange={(e) =>
                  handleSettingChange('weeklyReport', e.target.checked)
                }
              />
              <span className="slider"></span>
            </label>
          </div>
        </SettingsSection>

        {/* Privacy Settings */}
        <SettingsSection
          title="Privacy & Security"
          description="Manage your privacy and security preferences"
        >
          <div className="setting-item">
            <div className="setting-label">
              <label>Privacy Level</label>
              <small>Control who can see your profile and activities</small>
            </div>
            <select
              value={settings.privacyLevel}
              onChange={(e) => handleSettingChange('privacyLevel', e.target.value)}
              className="setting-select"
            >
              <option value="public">Public</option>
              <option value="private">Private</option>
              <option value="team">Team Only</option>
            </select>
          </div>

          <div className="setting-item toggle">
            <div className="setting-label">
              <label>Auto-Save</label>
              <small>Automatically save your changes</small>
            </div>
            <label className="toggle-switch">
              <input
                type="checkbox"
                checked={settings.autoSave}
                onChange={(e) =>
                  handleSettingChange('autoSave', e.target.checked)
                }
              />
              <span className="slider"></span>
            </label>
          </div>

          <button className="btn btn-secondary">
            🔐 Change Password
          </button>
        </SettingsSection>

        {/* Account Settings */}
        <SettingsSection
          title="Account"
          description="Manage your account"
        >
          <div className="account-actions">
            <button className="btn btn-secondary">📥 Download Data</button>
            <button className="btn btn-danger">🗑️ Delete Account</button>
          </div>
        </SettingsSection>

        {/* Save Button */}
        <div className="settings-footer">
          <button
            onClick={handleSaveSettings}
            disabled={loading}
            className="btn btn-primary btn-large"
          >
            {loading ? 'Saving...' : 'Save Settings'}
          </button>
        </div>
      </div>
    </div>
  );
};

export default SettingsPage;