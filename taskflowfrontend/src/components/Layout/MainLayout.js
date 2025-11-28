
frontend_src_components_Layout_MainLayout.js
// src/components/Layout/MainLayout.js - Main Layout Wrapper Component

import React, { useState } from 'react';
import Header from './Header';
import Sidebar from './Sidebar';
import Footer from './Footer';
import './Layout.css';

const MainLayout = ({ children }) => {
  const [sidebarOpen, setSidebarOpen] = useState(true);

  const toggleSidebar = () => {
    setSidebarOpen(!sidebarOpen);
  };

  return (
    <div className="main-layout">
      <Header />
      <div className="layout-container">
        <Sidebar isOpen={sidebarOpen} onToggle={toggleSidebar} />
        <main className={`layout-main ${sidebarOpen ? 'sidebar-open' : 'sidebar-closed'}`}>
          <div className="main-content">
            {children}
          </div>
          <Footer />
        </main>
      </div>
    </div>
  );
};

export default MainLayout;