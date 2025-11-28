// src/components/Common/Avatar.js - User Avatar Component

import React from 'react';
import '../Common/Common.css';

const Avatar = ({
  name,
  image = null,
  size = 'md',
  status = null,
  onClick = null,
  className = '',
}) => {
  const getInitials = (fullName) => {
    if (!fullName) return '?';
    return fullName
      .split(' ')
      .map(n => n.charAt(0))
      .join('')
      .toUpperCase()
      .slice(0, 2);
  };

  const avatarClass = `avatar avatar-${size} ${onClick ? 'clickable' : ''} ${className}`;

  return (
    <div className={avatarClass} onClick={onClick} title={name}>
      {image ? (
        <img src={image} alt={name} className="avatar-image" />
      ) : (
        <div className="avatar-initials">{getInitials(name)}</div>
      )}
      {status && <span className={`avatar-status avatar-status-${status}`}></span>}
    </div>
  );
};

export default Avatar;