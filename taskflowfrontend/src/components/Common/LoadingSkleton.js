// src/components/Common/LoadingSkleton.js - Loading Skeleton Component

import React from 'react';
import '../Common/Common.css';

const LoadingSkleton = ({
  variant = 'text',
  width = '100%',
  height = 'auto',
  count = 1,
  circle = false,
  className = '',
}) => {
  const skeletonItems = Array.from({ length: count }, (_, i) => i);

  const skeletonClass = `skeleton skeleton-${variant} ${circle ? 'skeleton-circle' : ''} ${className}`;

  const style = {
    width,
    height: variant === 'text' ? '16px' : height,
  };

  if (variant === 'card') {
    return (
      <div className="skeleton-card">
        <div className="skeleton-card-header">
          <div className="skeleton skeleton-circle" style={{ width: '40px', height: '40px' }}></div>
          <div style={{ flex: 1 }}>
            <div className="skeleton skeleton-text" style={{ marginBottom: '8px' }}></div>
            <div className="skeleton skeleton-text" style={{ width: '60%' }}></div>
          </div>
        </div>
        <div className="skeleton-card-body">
          <div className="skeleton skeleton-text" style={{ marginBottom: '8px' }}></div>
          <div className="skeleton skeleton-text" style={{ marginBottom: '8px' }}></div>
          <div className="skeleton skeleton-text" style={{ width: '80%' }}></div>
        </div>
      </div>
    );
  }

  if (variant === 'table') {
    return (
      <div className="skeleton-table">
        {skeletonItems.map((i) => (
          <div key={i} className="skeleton-table-row">
            <div className="skeleton skeleton-text"></div>
            <div className="skeleton skeleton-text"></div>
            <div className="skeleton skeleton-text"></div>
            <div className="skeleton skeleton-text" style={{ width: '60%' }}></div>
          </div>
        ))}
      </div>
    );
  }

  return (
    <>
      {skeletonItems.map((i) => (
        <div key={i} className={skeletonClass} style={style}></div>
      ))}
    </>
  );
};

export default LoadingSkleton;