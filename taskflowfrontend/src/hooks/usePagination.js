// src/hooks/usePagination.js - Pagination Hook

import { useState, useCallback } from 'react';

export const usePagination = (initialPage = 1, itemsPerPage = 20) => {
  const [currentPage, setCurrentPage] = useState(initialPage);
  const [itemsPerPage, setItemsPerPage] = useState(itemsPerPage);
  const [totalItems, setTotalItems] = useState(0);

  const totalPages = Math.ceil(totalItems / itemsPerPage);

  const goToPage = useCallback((page) => {
    if (page >= 1 && page <= totalPages) {
      setCurrentPage(page);
    }
  }, [totalPages]);

  const nextPage = useCallback(() => {
    goToPage(currentPage + 1);
  }, [currentPage, goToPage]);

  const prevPage = useCallback(() => {
    goToPage(currentPage - 1);
  }, [currentPage, goToPage]);

  const getOffset = () => (currentPage - 1) * itemsPerPage;

  return {
    currentPage,
    totalPages,
    itemsPerPage,
    totalItems,
    setTotalItems,
    goToPage,
    nextPage,
    prevPage,
    getOffset,
  };
};