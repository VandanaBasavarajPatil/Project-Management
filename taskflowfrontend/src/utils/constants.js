// src/utils/constants.js - Application Constants

// API Configuration
export const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';
export const API_TIMEOUT = 30000; // 30 seconds

// Issue Types
export const ISSUE_TYPES = {
  BUG: 'bug',
  FEATURE: 'feature',
  IMPROVEMENT: 'improvement',
  TASK: 'task',
  DOCUMENTATION: 'documentation',
};

export const ISSUE_TYPE_LABELS = {
  bug: 'Bug',
  feature: 'Feature',
  improvement: 'Improvement',
  task: 'Task',
  documentation: 'Documentation',
};

// Issue Status
export const ISSUE_STATUS = {
  OPEN: 'open',
  IN_PROGRESS: 'in_progress',
  IN_REVIEW: 'in_review',
  RESOLVED: 'resolved',
  CLOSED: 'closed',
};

export const ISSUE_STATUS_LABELS = {
  open: 'Open',
  in_progress: 'In Progress',
  in_review: 'In Review',
  resolved: 'Resolved',
  closed: 'Closed',
};

// Priority Levels
export const PRIORITY_LEVELS = {
  LOW: 'low',
  MEDIUM: 'medium',
  HIGH: 'high',
  CRITICAL: 'critical',
};

export const PRIORITY_LABELS = {
  low: 'Low',
  medium: 'Medium',
  high: 'High',
  critical: 'Critical',
};

// Sprint Status
export const SPRINT_STATUS = {
  PLANNING: 'planning',
  ACTIVE: 'active',
  COMPLETED: 'completed',
};

export const SPRINT_STATUS_LABELS = {
  planning: 'Planning',
  active: 'Active',
  completed: 'Completed',
};

// User Roles
export const USER_ROLES = {
  ADMIN: 'admin',
  PROJECT_LEAD: 'project_lead',
  DEVELOPER: 'developer',
  VIEWER: 'viewer',
};

export const USER_ROLE_LABELS = {
  admin: 'Administrator',
  project_lead: 'Project Lead',
  developer: 'Developer',
  viewer: 'Viewer',
};

// Notification Types
export const NOTIFICATION_TYPES = {
  ISSUE_CREATED: 'issue_created',
  ISSUE_UPDATED: 'issue_updated',
  ISSUE_ASSIGNED: 'issue_assigned',
  COMMENT_ADDED: 'comment_added',
  SPRINT_STARTED: 'sprint_started',
  SPRINT_COMPLETED: 'sprint_completed',
  MEMBER_JOINED: 'member_joined',
  PROJECT_UPDATED: 'project_updated',
};

// Pagination
export const DEFAULT_PAGE_SIZE = 10;
export const PAGE_SIZE_OPTIONS = [10, 20, 50, 100];

// Chart Colors
export const CHART_COLORS = [
  '#3182CE', // Blue
  '#ED8936', // Orange
  '#38A169', // Green
  '#EF4444', // Red
  '#9F7AEA', // Purple
  '#06B6D4', // Cyan
];

// Local Storage Keys
export const STORAGE_KEYS = {
  THEME: 'taskflow_theme',
  SIDEBAR_STATE: 'taskflow_sidebar_open',
  USER_PREFERENCES: 'taskflow_user_preferences',
  RECENT_PROJECTS: 'taskflow_recent_projects',
  FILTERS: 'taskflow_filters',
};

// Date Formats
export const DATE_FORMATS = {
  DISPLAY: 'MMM dd, yyyy',
  DISPLAY_TIME: 'MMM dd, yyyy HH:mm',
  API: 'yyyy-MM-dd',
  INPUT: 'yyyy-MM-dd',
};

// Error Messages
export const ERROR_MESSAGES = {
  NETWORK_ERROR: 'Network error. Please check your connection.',
  SERVER_ERROR: 'Server error. Please try again later.',
  UNAUTHORIZED: 'You are not authorized to perform this action.',
  FORBIDDEN: 'You do not have permission to access this resource.',
  NOT_FOUND: 'Resource not found.',
  VALIDATION_ERROR: 'Please check your input and try again.',
  UNKNOWN_ERROR: 'An unknown error occurred. Please try again.',
};

// Success Messages
export const SUCCESS_MESSAGES = {
  CREATED: 'Created successfully.',
  UPDATED: 'Updated successfully.',
  DELETED: 'Deleted successfully.',
  SAVED: 'Saved successfully.',
};

// Request Methods
export const HTTP_METHODS = {
  GET: 'GET',
  POST: 'POST',
  PUT: 'PUT',
  PATCH: 'PATCH',
  DELETE: 'DELETE',
};

// Regex Patterns
export const REGEX_PATTERNS = {
  EMAIL: /^[^\s@]+@[^\s@]+\.[^\s@]+$/,
  URL: /^https?:\/\/.+/,
  PHONE: /^[\d\s\-\+\(\)]+$/,
  USERNAME: /^[a-zA-Z0-9_-]{3,16}$/,
  PASSWORD: /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$/,
};

export default {
  API_BASE_URL,
  API_TIMEOUT,
  ISSUE_TYPES,
  ISSUE_STATUS,
  PRIORITY_LEVELS,
  SPRINT_STATUS,
  USER_ROLES,
  NOTIFICATION_TYPES,
  DEFAULT_PAGE_SIZE,
  STORAGE_KEYS,
  DATE_FORMATS,
};