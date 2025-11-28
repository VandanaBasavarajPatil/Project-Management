
frontend_src_components_Layout_Footer.js
// src/components/Layout/Footer.js - Application Footer Component

import React from 'react';
import { Link } from 'react-router-dom';
import './Layout.css';

const Footer = () => {
  const currentYear = new Date().getFullYear();

  return (
    <footer className="footer">
      <div className="footer-container">
        <div className="footer-section">
          <h4>TaskFlow</h4>
          <p>Professional project management and issue tracking solution.</p>
        </div>

        <div className="footer-section">
          <h5>Product</h5>
          <ul>
            <li><Link to="/features">Features</Link></li>
            <li><Link to="/pricing">Pricing</Link></li>
            <li><Link to="/download">Download</Link></li>
            <li><Link to="/changelog">Changelog</Link></li>
          </ul>
        </div>

        <div className="footer-section">
          <h5>Company</h5>
          <ul>
            <li><Link to="/about">About Us</Link></li>
            <li><Link to="/blog">Blog</Link></li>
            <li><Link to="/careers">Careers</Link></li>
            <li><Link to="/contact">Contact</Link></li>
          </ul>
        </div>

        <div className="footer-section">
          <h5>Resources</h5>
          <ul>
            <li><Link to="/docs">Documentation</Link></li>
            <li><Link to="/help">Help Center</Link></li>
            <li><Link to="/community">Community</Link></li>
            <li><Link to="/status">Status Page</Link></li>
          </ul>
        </div>

        <div className="footer-section">
          <h5>Legal</h5>
          <ul>
            <li><Link to="/privacy">Privacy Policy</Link></li>
            <li><Link to="/terms">Terms & Conditions</Link></li>
            <li><Link to="/security">Security</Link></li>
            <li><Link to="/cookies">Cookie Policy</Link></li>
          </ul>
        </div>
      </div>

      <div className="footer-bottom">
        <p>&copy; {currentYear} TaskFlow. All rights reserved.</p>
        <div className="social-links">
          <a href="#twitter" title="Twitter">𝕏</a>
          <a href="#github" title="GitHub">⚙️</a>
          <a href="#linkedin" title="LinkedIn">💼</a>
          <a href="#facebook" title="Facebook">📘</a>
        </div>
      </div>
    </footer>
  );
};

export default Footer;