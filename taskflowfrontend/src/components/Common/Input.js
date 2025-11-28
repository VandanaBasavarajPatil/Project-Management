// src/components/Common/Input.js - Reusable Input Component

import React, { useState } from 'react';
import '../Common/Common.css';

const Input = ({
  type = 'text',
  name,
  value,
  onChange,
  onBlur,
  placeholder = '',
  label = null,
  error = null,
  helperText = null,
  disabled = false,
  required = false,
  autoComplete = 'off',
  icon = null,
  maxLength = null,
  pattern = null,
  className = '',
  ...props
}) => {
  const [focused, setFocused] = useState(false);

  const inputClass = `input-field ${error ? 'input-error' : ''} ${focused ? 'focused' : ''} ${icon ? 'input-with-icon' : ''} ${className}`;

  return (
    <div className="input-wrapper">
      {label && (
        <label className="input-label">
          {label}
          {required && <span className="required">*</span>}
        </label>
      )}

      <div className="input-container">
        {icon && <span className="input-icon">{icon}</span>}
        <input
          type={type}
          name={name}
          value={value}
          onChange={onChange}
          onBlur={(e) => {
            setFocused(false);
            onBlur && onBlur(e);
          }}
          onFocus={() => setFocused(true)}
          placeholder={placeholder}
          className={inputClass}
          disabled={disabled}
          required={required}
          autoComplete={autoComplete}
          maxLength={maxLength}
          pattern={pattern}
          {...props}
        />
      </div>

      {maxLength && (
        <span className="char-count">
          {value?.length || 0}/{maxLength}
        </span>
      )}

      {error && <span className="input-error-text">⚠️ {error}</span>}
      {helperText && !error && <span className="input-helper-text">ℹ️ {helperText}</span>}
    </div>
  );
};

export default Input;