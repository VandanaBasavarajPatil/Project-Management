// src/components/Common/Spinner.js - Loading Spinner Component

import React from 'react';
import '../Common/Common.css';

const Spinner = ({
  size = 'md',
  color = 'primary',
  fullscreen = false,
  message = null,
  className = '',
}) => {
  const spinnerClass = `spinner spinner-${size} spinner-${color} ${className}`;

  if (fullscreen) {
    return (
      <div className="spinner-fullscreen">
        <div className="spinner-content">
          <div className={spinnerClass}></div>
          {message && <p className="spinner-message">{message}</p>}
        </div>
      </div>
    );
  }

  return (
    <div className="spinner-wrapper">
      <div className={spinnerClass}></div>
      {message && <p className="spinner-message">{message}</p>}
    </div>
  );
};

export default Spinner;