
frontend_src_utils_dateUtils.js
// src/utils/dateUtils.js - Date Manipulation Functions

/**
 * Get start of day
 */
export const getStartOfDay = (date = new Date()) => {
  const d = new Date(date);
  d.setHours(0, 0, 0, 0);
  return d;
};

/**
 * Get end of day
 */
export const getEndOfDay = (date = new Date()) => {
  const d = new Date(date);
  d.setHours(23, 59, 59, 999);
  return d;
};

/**
 * Get start of week
 */
export const getStartOfWeek = (date = new Date()) => {
  const d = new Date(date);
  const day = d.getDay();
  const diff = d.getDate() - day;
  return new Date(d.setDate(diff));
};

/**
 * Get end of week
 */
export const getEndOfWeek = (date = new Date()) => {
  const d = new Date(date);
  const day = d.getDay();
  const diff = d.getDate() - day + 6;
  d.setDate(diff);
  d.setHours(23, 59, 59, 999);
  return d;
};

/**
 * Get start of month
 */
export const getStartOfMonth = (date = new Date()) => {
  return new Date(date.getFullYear(), date.getMonth(), 1);
};

/**
 * Get end of month
 */
export const getEndOfMonth = (date = new Date()) => {
  return new Date(date.getFullYear(), date.getMonth() + 1, 0, 23, 59, 59, 999);
};

/**
 * Get start of year
 */
export const getStartOfYear = (date = new Date()) => {
  return new Date(date.getFullYear(), 0, 1);
};

/**
 * Get end of year
 */
export const getEndOfYear = (date = new Date()) => {
  return new Date(date.getFullYear(), 11, 31, 23, 59, 59, 999);
};

/**
 * Add days to date
 */
export const addDays = (date, days) => {
  const result = new Date(date);
  result.setDate(result.getDate() + days);
  return result;
};

/**
 * Add months to date
 */
export const addMonths = (date, months) => {
  const result = new Date(date);
  result.setMonth(result.getMonth() + months);
  return result;
};

/**
 * Add years to date
 */
export const addYears = (date, years) => {
  const result = new Date(date);
  result.setFullYear(result.getFullYear() + years);
  return result;
};

/**
 * Subtract days from date
 */
export const subtractDays = (date, days) => {
  return addDays(date, -days);
};

/**
 * Subtract months from date
 */
export const subtractMonths = (date, months) => {
  return addMonths(date, -months);
};

/**
 * Subtract years from date
 */
export const subtractYears = (date, years) => {
  return addYears(date, -years);
};

/**
 * Get days between two dates
 */
export const getDaysBetween = (startDate, endDate) => {
  const millisecondsPerDay = 24 * 60 * 60 * 1000;
  return Math.floor((new Date(endDate) - new Date(startDate)) / millisecondsPerDay);
};

/**
 * Check if date is today
 */
export const isToday = (date) => {
  const today = new Date();
  return (
    date.getDate() === today.getDate() &&
    date.getMonth() === today.getMonth() &&
    date.getFullYear() === today.getFullYear()
  );
};

/**
 * Check if date is in the past
 */
export const isPast = (date) => {
  return new Date(date) < new Date();
};

/**
 * Check if date is in the future
 */
export const isFuture = (date) => {
  return new Date(date) > new Date();
};

/**
 * Check if date is in the same week
 */
export const isSameWeek = (date1, date2) => {
  const start1 = getStartOfWeek(date1);
  const start2 = getStartOfWeek(date2);
  return start1.getTime() === start2.getTime();
};

/**
 * Check if date is in the same month
 */
export const isSameMonth = (date1, date2) => {
  return (
    date1.getMonth() === date2.getMonth() &&
    date1.getFullYear() === date2.getFullYear()
  );
};

/**
 * Check if date is in the same year
 */
export const isSameYear = (date1, date2) => {
  return date1.getFullYear() === date2.getFullYear();
};

/**
 * Check if date is a leap year
 */
export const isLeapYear = (date) => {
  const year = date.getFullYear();
  return (year % 4 === 0 && year % 100 !== 0) || year % 400 === 0;
};

/**
 * Get number of days in month
 */
export const getDaysInMonth = (date) => {
  return new Date(date.getFullYear(), date.getMonth() + 1, 0).getDate();
};

/**
 * Get week number of year
 */
export const getWeekNumber = (date) => {
  const d = new Date(Date.UTC(date.getFullYear(), date.getMonth(), date.getDate()));
  const dayNum = d.getUTCDay() || 7;
  d.setUTCDate(d.getUTCDate() + 4 - dayNum);
  const yearStart = new Date(Date.UTC(d.getUTCFullYear(), 0, 1));
  return Math.ceil(((d - yearStart) / 86400000 + 1) / 7);
};

/**
 * Get day name
 */
export const getDayName = (date, locale = 'en-US') => {
  return date.toLocaleDateString(locale, { weekday: 'long' });
};

/**
 * Get month name
 */
export const getMonthName = (date, locale = 'en-US') => {
  return date.toLocaleDateString(locale, { month: 'long' });
};

/**
 * Get short month name
 */
export const getMonthNameShort = (date, locale = 'en-US') => {
  return date.toLocaleDateString(locale, { month: 'short' });
};

/**
 * Generate date range
 */
export const generateDateRange = (startDate, endDate) => {
  const dates = [];
  let current = new Date(startDate);

  while (current <= endDate) {
    dates.push(new Date(current));
    current = addDays(current, 1);
  }

  return dates;
};

export default {
  getStartOfDay,
  getEndOfDay,
  getStartOfWeek,
  getEndOfWeek,
  getStartOfMonth,
  getEndOfMonth,
  getStartOfYear,
  getEndOfYear,
  addDays,
  addMonths,
  addYears,
  subtractDays,
  subtractMonths,
  subtractYears,
  getDaysBetween,
  isToday,
  isPast,
  isFuture,
  isSameWeek,
  isSameMonth,
  isSameYear,
  isLeapYear,
  getDaysInMonth,
  getWeekNumber,
  getDayName,
  getMonthName,
  getMonthNameShort,
  generateDateRange,
};