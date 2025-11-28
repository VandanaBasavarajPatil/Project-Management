// src/components/Common/Pagination.js - Pagination Component

import React from 'react';
import '../Common/Common.css';

const Pagination = ({
  currentPage = 1,
  totalPages = 1,
  onPageChange,
  onPrevious,
  onNext,
  showEllipsis = true,
  className = '',
}) => {
  const getPageNumbers = () => {
    const pages = [];
    const maxVisible = 5;

    if (totalPages <= maxVisible) {
      for (let i = 1; i <= totalPages; i++) {
        pages.push(i);
      }
    } else {
      pages.push(1);

      if (currentPage > 3) {
        if (showEllipsis) pages.push('...');
      }

      const start = Math.max(2, currentPage - 1);
      const end = Math.min(totalPages - 1, currentPage + 1);

      for (let i = start; i <= end; i++) {
        pages.push(i);
      }

      if (currentPage < totalPages - 2) {
        if (showEllipsis) pages.push('...');
      }

      pages.push(totalPages);
    }

    return pages;
  };

  const paginationClass = `pagination ${className}`;

  return (
    <div className={paginationClass}>
      <button
        onClick={onPrevious}
        disabled={currentPage === 1}
        className="pagination-btn pagination-prev"
        aria-label="Previous page"
      >
        ← Previous
      </button>

      <div className="pagination-numbers">
        {getPageNumbers().map((page, idx) => (
          <button
            key={idx}
            onClick={() => page !== '...' && onPageChange(page)}
            className={`pagination-number ${
              page === currentPage ? 'active' : ''
            } ${page === '...' ? 'disabled' : ''}`}
            disabled={page === '...'}
            aria-label={`Go to page ${page}`}
            aria-current={page === currentPage ? 'page' : undefined}
          >
            {page}
          </button>
        ))}
      </div>

      <button
        onClick={onNext}
        disabled={currentPage === totalPages}
        className="pagination-btn pagination-next"
        aria-label="Next page"
      >
        Next →
      </button>

      <span className="pagination-info">
        Page {currentPage} of {totalPages}
      </span>
    </div>
  );
};

export default Pagination;