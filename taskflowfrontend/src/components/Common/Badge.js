// src/components/Common/Badge.js - Status Badge Component

import React from 'react';
import '../Common/Common.css';

const Badge = ({
  children,
  variant = 'default',
  size = 'md',
  icon = null,
  className = '',
}) => {
  const badgeClass = `badge badge-${variant} badge-${size} ${className}`;

  return (
    <span className={badgeClass}>
      {icon && <span className="badge-icon">{icon}</span>}
      {children}
    </span>
  );
};

export default Badge;