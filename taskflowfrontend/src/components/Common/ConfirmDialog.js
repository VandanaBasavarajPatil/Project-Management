// src/components/Common/ConfirmDialog.js - Confirmation Dialog Component

import React from 'react';
import Modal from './Modal';
import '../Common/Common.css';

const ConfirmDialog = ({
  isOpen,
  title = 'Confirm Action',
  message = 'Are you sure?',
  confirmText = 'Confirm',
  cancelText = 'Cancel',
  onConfirm,
  onCancel,
  type = 'warning',
  loading = false,
}) => {
  const footer = (
    <div className="confirm-actions">
      <button
        onClick={onCancel}
        disabled={loading}
        className="btn btn-secondary"
      >
        {cancelText}
      </button>
      <button
        onClick={onConfirm}
        disabled={loading}
        className={`btn btn-${type === 'danger' ? 'danger' : 'primary'}`}
      >
        {loading ? (
          <>
            <span className="spinner-small"></span>
            Processing...
          </>
        ) : (
          confirmText
        )}
      </button>
    </div>
  );

  return (
    <Modal
      isOpen={isOpen}
      onClose={onCancel}
      title={title}
      size="sm"
      footer={footer}
    >
      <p className={`confirm-message confirm-${type}`}>{message}</p>
    </Modal>
  );
};

export default ConfirmDialog;