// src/components/Common/Select.js - Reusable Select Component

import React, { useState } from 'react';
import '../Common/Common.css';

const Select = ({
  name,
  value,
  onChange,
  options = [],
  label = null,
  error = null,
  helperText = null,
  disabled = false,
  required = false,
  placeholder = 'Select an option...',
  className = '',
  ...props
}) => {
  const [focused, setFocused] = useState(false);

  const selectClass = `select-field ${error ? 'select-error' : ''} ${focused ? 'focused' : ''} ${className}`;

  return (
    <div className="select-wrapper">
      {label && (
        <label className="select-label">
          {label}
          {required && <span className="required">*</span>}
        </label>
      )}

      <select
        name={name}
        value={value}
        onChange={onChange}
        onBlur={() => setFocused(false)}
        onFocus={() => setFocused(true)}
        className={selectClass}
        disabled={disabled}
        required={required}
        {...props}
      >
        <option value="">{placeholder}</option>
        {options.map((option) => (
          <option key={option.value} value={option.value}>
            {option.label}
          </option>
        ))}
      </select>

      {error && <span className="select-error-text">⚠️ {error}</span>}
      {helperText && !error && <span className="select-helper-text">ℹ️ {helperText}</span>}
    </div>
  );
};

export default Select;