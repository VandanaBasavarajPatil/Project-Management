// src/components/Common/Modal.js - Reusable Modal/Dialog Component

import React, { useEffect } from 'react';
import '../Common/Common.css';

const Modal = ({
  isOpen,
  onClose,
  title,
  children,
  size = 'md',
  showCloseButton = true,
  closeOnBackdropClick = true,
  footer = null,
}) => {
  useEffect(() => {
    if (isOpen) {
      document.body.style.overflow = 'hidden';
    } else {
      document.body.style.overflow = 'auto';
    }

    return () => {
      document.body.style.overflow = 'auto';
    };
  }, [isOpen]);

  if (!isOpen) return null;

  const handleBackdropClick = (e) => {
    if (closeOnBackdropClick && e.target === e.currentTarget) {
      onClose();
    }
  };

  const modalClass = `modal-overlay ${isOpen ? 'open' : ''}`;
  const contentClass = `modal-content modal-${size}`;

  return (
    <div className={modalClass} onClick={handleBackdropClick}>
      <div className={contentClass}>
        {/* Modal Header */}
        <div className="modal-header">
          <h2 className="modal-title">{title}</h2>
          {showCloseButton && (
            <button
              onClick={onClose}
              className="modal-close-btn"
              aria-label="Close modal"
            >
              ✕
            </button>
          )}
        </div>

        {/* Modal Body */}
        <div className="modal-body">{children}</div>

        {/* Modal Footer */}
        {footer && <div className="modal-footer">{footer}</div>}
      </div>
    </div>
  );
};

export default Modal;