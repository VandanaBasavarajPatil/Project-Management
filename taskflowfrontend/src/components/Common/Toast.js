// src/components/Common/Toast.js - Toast Notification Component

import React, { useEffect, useState } from 'react';
import '../Common/Common.css';

const Toast = ({
  message,
  type = 'info',
  duration = 3000,
  onClose,
  action = null,
}) => {
  const [isVisible, setIsVisible] = useState(true);

  useEffect(() => {
    const timer = setTimeout(() => {
      setIsVisible(false);
      onClose && onClose();
    }, duration);

    return () => clearTimeout(timer);
  }, [duration, onClose]);

  if (!isVisible) return null;

  const getIcon = () => {
    const icons = {
      success: '✓',
      error: '✕',
      warning: '⚠️',
      info: 'ℹ️',
    };
    return icons[type] || icons.info;
  };

  const toastClass = `toast toast-${type}`;

  return (
    <div className={toastClass}>
      <div className="toast-content">
        <span className="toast-icon">{getIcon()}</span>
        <span className="toast-message">{message}</span>
      </div>
      {action && <button className="toast-action">{action}</button>}
      <button
        onClick={() => {
          setIsVisible(false);
          onClose && onClose();
        }}
        className="toast-close"
        aria-label="Close toast"
      >
        ✕
      </button>
    </div>
  );
};

export default Toast;