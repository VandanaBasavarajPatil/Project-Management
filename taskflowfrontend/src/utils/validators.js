// src/utils/validators.js - Data Validation Functions

import { REGEX_PATTERNS } from './constants';

/**
 * Validate email
 */
export const validateEmail = (email) => {
  return REGEX_PATTERNS.EMAIL.test(email);
};

/**
 * Validate password
 */
export const validatePassword = (password) => {
  return REGEX_PATTERNS.PASSWORD.test(password);
};

/**
 * Validate URL
 */
export const validateURL = (url) => {
  return REGEX_PATTERNS.URL.test(url);
};

/**
 * Validate phone number
 */
export const validatePhone = (phone) => {
  return REGEX_PATTERNS.PHONE.test(phone);
};

/**
 * Validate username
 */
export const validateUsername = (username) => {
  return REGEX_PATTERNS.USERNAME.test(username);
};

/**
 * Validate required field
 */
export const validateRequired = (value) => {
  if (typeof value === 'string') {
    return value.trim().length > 0;
  }
  return value !== null && value !== undefined;
};

/**
 * Validate min length
 */
export const validateMinLength = (value, min) => {
  return value.length >= min;
};

/**
 * Validate max length
 */
export const validateMaxLength = (value, max) => {
  return value.length <= max;
};

/**
 * Validate min value
 */
export const validateMin = (value, min) => {
  return Number(value) >= min;
};

/**
 * Validate max value
 */
export const validateMax = (value, max) => {
  return Number(value) <= max;
};

/**
 * Validate field against pattern
 */
export const validatePattern = (value, pattern) => {
  return pattern.test(value);
};

/**
 * Validate array is not empty
 */
export const validateArrayNotEmpty = (array) => {
  return Array.isArray(array) && array.length > 0;
};

/**
 * Validate object is not empty
 */
export const validateObjectNotEmpty = (obj) => {
  return Object.keys(obj).length > 0;
};

/**
 * Validate date is valid
 */
export const validateDateFormat = (dateString) => {
  const date = new Date(dateString);
  return date instanceof Date && !isNaN(date);
};

/**
 * Validate date is in future
 */
export const validateFutureDate = (dateString) => {
  const date = new Date(dateString);
  return date > new Date();
};

/**
 * Validate date is in past
 */
export const validatePastDate = (dateString) => {
  const date = new Date(dateString);
  return date < new Date();
};

/**
 * Validate date range
 */
export const validateDateRange = (startDate, endDate) => {
  return new Date(startDate) <= new Date(endDate);
};

/**
 * Validate credit card number (Luhn algorithm)
 */
export const validateCreditCard = (cardNumber) => {
  const digits = cardNumber.replace(/\D/g, '');
  let sum = 0;
  let isEven = false;

  for (let i = digits.length - 1; i >= 0; i--) {
    let digit = parseInt(digits.charAt(i), 10);

    if (isEven) {
      digit *= 2;
      if (digit > 9) {
        digit -= 9;
      }
    }

    sum += digit;
    isEven = !isEven;
  }

  return sum % 10 === 0;
};

/**
 * Validate JSON string
 */
export const validateJSON = (jsonString) => {
  try {
    JSON.parse(jsonString);
    return true;
  } catch (e) {
    return false;
  }
};

/**
 * Validate file size
 */
export const validateFileSize = (file, maxSizeInMB) => {
  const maxSizeInBytes = maxSizeInMB * 1024 * 1024;
  return file.size <= maxSizeInBytes;
};

/**
 * Validate file type
 */
export const validateFileType = (file, allowedTypes) => {
  return allowedTypes.includes(file.type);
};

/**
 * Validate form data
 */
export const validateForm = (data, rules) => {
  const errors = {};

  Object.keys(rules).forEach((field) => {
    const fieldRules = rules[field];
    const value = data[field];

    for (const rule of fieldRules) {
      const { type, params, message } = rule;

      let isValid = true;

      switch (type) {
        case 'required':
          isValid = validateRequired(value);
          break;
        case 'email':
          isValid = validateEmail(value);
          break;
        case 'minLength':
          isValid = validateMinLength(value, params);
          break;
        case 'maxLength':
          isValid = validateMaxLength(value, params);
          break;
        case 'min':
          isValid = validateMin(value, params);
          break;
        case 'max':
          isValid = validateMax(value, params);
          break;
        default:
          break;
      }

      if (!isValid) {
        errors[field] = message || `${field} is invalid`;
        break;
      }
    }
  });

  return {
    isValid: Object.keys(errors).length === 0,
    errors,
  };
};

export default {
  validateEmail,
  validatePassword,
  validateURL,
  validatePhone,
  validateUsername,
  validateRequired,
  validateMinLength,
  validateMaxLength,
  validateMin,
  validateMax,
  validatePattern,
  validateArrayNotEmpty,
  validateObjectNotEmpty,
  validateDateFormat,
  validateFutureDate,
  validatePastDate,
  validateDateRange,
  validateCreditCard,
  validateJSON,
  validateFileSize,
  validateFileType,
  validateForm,
};