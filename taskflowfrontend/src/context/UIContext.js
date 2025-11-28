import React, { createContext, useState, useCallback } from 'react';

export const UIContext = createContext();

export const UIProvider = ({ children }) => {
  const [theme, setTheme] = useState(localStorage.getItem('theme') || 'light');
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [toasts, setToasts] = useState([]);
  const [modals, setModals] = useState({});

  const toggleTheme = useCallback(() => {
    setTheme((prevTheme) => {
      const newTheme = prevTheme === 'light' ? 'dark' : 'light';
      localStorage.setItem('theme', newTheme);
      document.documentElement.setAttribute('data-color-scheme', newTheme);
      return newTheme;
    });
  }, []);

  const toggleSidebar = useCallback(() => {
    setSidebarOpen((prev) => !prev);
  }, []);

  const addToast = useCallback((toast) => {
    const id = Math.random().toString(36).substr(2, 9);
    const newToast = { id, ...toast };
    setToasts((prev) => [...prev, newToast]);

    // Auto remove toast after duration (default 3000ms)
    const duration = toast.duration || 3000;
    if (duration > 0) {
      setTimeout(() => {
        removeToast(id);
      }, duration);
    }

    return id;
  }, []);

  const removeToast = useCallback((id) => {
    setToasts((prev) => prev.filter((t) => t.id !== id));
  }, []);

  const showModal = useCallback((modalName, data = null) => {
    setModals((prev) => ({
      ...prev,
      [modalName]: { isOpen: true, data },
    }));
  }, []);

  const hideModal = useCallback((modalName) => {
    setModals((prev) => ({
      ...prev,
      [modalName]: { isOpen: false, data: null },
    }));
  }, []);

  const toggleModal = useCallback((modalName, data = null) => {
    setModals((prev) => {
      const isCurrentlyOpen = prev[modalName]?.isOpen || false;
      return {
        ...prev,
        [modalName]: {
          isOpen: !isCurrentlyOpen,
          data: !isCurrentlyOpen ? data : null,
        },
      };
    });
  }, []);

  const isModalOpen = useCallback((modalName) => {
    return modals[modalName]?.isOpen || false;
  }, [modals]);

  const getModalData = useCallback(
    (modalName) => {
      return modals[modalName]?.data || null;
    },
    [modals]
  );

  const value = {
    theme,
    sidebarOpen,
    toasts,
    modals,
    toggleTheme,
    toggleSidebar,
    addToast,
    removeToast,
    showModal,
    hideModal,
    toggleModal,
    isModalOpen,
    getModalData,
  };

  return <UIContext.Provider value={value}>{children}</UIContext.Provider>;
};

export default UIContext;