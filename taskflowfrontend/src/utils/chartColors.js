// src/utils/chartColors.js - Chart Color Palettes and Utilities

/**
 * Primary Color Palette
 */
export const PRIMARY_COLORS = [
  '#3182CE', // Blue
  '#ED8936', // Orange
  '#38A169', // Green
  '#EF4444', // Red
  '#9F7AEA', // Purple
  '#06B6D4', // Cyan
];

/**
 * Extended Color Palette
 */
export const EXTENDED_COLORS = [
  '#3182CE', // Blue
  '#ED8936', // Orange
  '#38A169', // Green
  '#EF4444', // Red
  '#9F7AEA', // Purple
  '#06B6D4', // Cyan
  '#F59E0B', // Amber
  '#EC4899', // Pink
  '#8B5CF6', // Violet
  '#14B8A6', // Teal
  '#6366F1', // Indigo
  '#F97316', // Orange-600
];

/**
 * Status Colors
 */
export const STATUS_COLORS = {
  success: '#38A169',
  warning: '#ED8936',
  error: '#EF4444',
  info: '#3182CE',
  pending: '#F59E0B',
};

/**
 * Priority Colors
 */
export const PRIORITY_COLORS = {
  low: '#38A169',
  medium: '#F59E0B',
  high: '#ED8936',
  critical: '#EF4444',
};

/**
 * Issue Type Colors
 */
export const ISSUE_TYPE_COLORS = {
  bug: '#EF4444',
  feature: '#3182CE',
  improvement: '#38A169',
  task: '#ED8936',
  documentation: '#9F7AEA',
};

/**
 * Sprint Status Colors
 */
export const SPRINT_STATUS_COLORS = {
  planning: '#9CA3AF',
  active: '#3182CE',
  completed: '#38A169',
};

/**
 * Gradient Colors (for charts)
 */
export const GRADIENT_COLORS = {
  blue: {
    light: '#DBEAFE',
    medium: '#3182CE',
    dark: '#1E40AF',
  },
  green: {
    light: '#DCFCE7',
    medium: '#38A169',
    dark: '#15803D',
  },
  red: {
    light: '#FEE2E2',
    medium: '#EF4444',
    dark: '#991B1B',
  },
  orange: {
    light: '#FED7AA',
    medium: '#ED8936',
    dark: '#B45309',
  },
  purple: {
    light: '#F3E8FF',
    medium: '#9F7AEA',
    dark: '#6D28D9',
  },
  cyan: {
    light: '#CFFAFE',
    medium: '#06B6D4',
    dark: '#0E7490',
  },
};

/**
 * Light Mode Colors
 */
export const LIGHT_MODE_COLORS = {
  background: '#FFFFFF',
  surface: '#F9FAFB',
  text: '#111827',
  textSecondary: '#6B7280',
  border: '#E5E7EB',
  grid: '#F3F4F6',
};

/**
 * Dark Mode Colors
 */
export const DARK_MODE_COLORS = {
  background: '#1F2937',
  surface: '#111827',
  text: '#F9FAFB',
  textSecondary: '#D1D5DB',
  border: '#374151',
  grid: '#374151',
};

/**
 * Get color for status
 */
export const getStatusColor = (status) => {
  return STATUS_COLORS[status] || STATUS_COLORS.info;
};

/**
 * Get color for priority
 */
export const getPriorityColor = (priority) => {
  return PRIORITY_COLORS[priority] || PRIORITY_COLORS.medium;
};

/**
 * Get color for issue type
 */
export const getIssueTypeColor = (type) => {
  return ISSUE_TYPE_COLORS[type] || PRIMARY_COLORS[0];
};

/**
 * Get color from array by index (cycling)
 */
export const getColorByIndex = (index, colors = PRIMARY_COLORS) => {
  return colors[index % colors.length];
};

/**
 * Generate random color
 */
export const getRandomColor = () => {
  return PRIMARY_COLORS[Math.floor(Math.random() * PRIMARY_COLORS.length)];
};

/**
 * Get lighter shade of color
 */
export const getLighterColor = (hex) => {
  const color = parseInt(hex.slice(1), 16);
  const r = (color >> 16) & 255;
  const g = (color >> 8) & 255;
  const b = color & 255;

  const lighter = Math.round(
    (r + 255) / 2
  ).toString(16).padStart(2, '0') +
    Math.round((g + 255) / 2).toString(16).padStart(2, '0') +
    Math.round((b + 255) / 2).toString(16).padStart(2, '0');

  return '#' + lighter;
};

/**
 * Get darker shade of color
 */
export const getDarkerColor = (hex) => {
  const color = parseInt(hex.slice(1), 16);
  const r = Math.round(((color >> 16) & 255) * 0.7);
  const g = Math.round(((color >> 8) & 255) * 0.7);
  const b = Math.round((color & 255) * 0.7);

  const darker = r.toString(16).padStart(2, '0') +
    g.toString(16).padStart(2, '0') +
    b.toString(16).padStart(2, '0');

  return '#' + darker;
};

/**
 * Convert hex color to RGB
 */
export const hexToRgb = (hex) => {
  const result = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);
  return result ? {
    r: parseInt(result[1], 16),
    g: parseInt(result[2], 16),
    b: parseInt(result[3], 16),
  } : null;
};

/**
 * Convert RGB to hex color
 */
export const rgbToHex = (r, g, b) => {
  return '#' + [r, g, b].map(x => {
    const hex = x.toString(16);
    return hex.length === 1 ? '0' + hex : hex;
  }).join('');
};

/**
 * Get theme colors
 */
export const getThemeColors = (isDarkMode = false) => {
  return isDarkMode ? DARK_MODE_COLORS : LIGHT_MODE_COLORS;
};

/**
 * Create gradient color stops
 */
export const createGradientStops = (colors) => {
  return colors.map((color, index) => ({
    color,
    offset: (index / (colors.length - 1)) * 100,
  }));
};

export default {
  PRIMARY_COLORS,
  EXTENDED_COLORS,
  STATUS_COLORS,
  PRIORITY_COLORS,
  ISSUE_TYPE_COLORS,
  SPRINT_STATUS_COLORS,
  GRADIENT_COLORS,
  LIGHT_MODE_COLORS,
  DARK_MODE_COLORS,
  getStatusColor,
  getPriorityColor,
  getIssueTypeColor,
  getColorByIndex,
  getRandomColor,
  getLighterColor,
  getDarkerColor,
  hexToRgb,
  rgbToHex,
  getThemeColors,
  createGradientStops,
};