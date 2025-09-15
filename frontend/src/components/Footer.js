import React from "react";

const Footer = () => {
  return (
    <footer className="footer">
      <div className="container" style={{ display: 'grid', gridTemplateColumns: '2fr 1fr 1fr 1fr', gap: 'var(--spacing-xl)' }}>
        <div>
          <h4>Shopy</h4>
          <p style={{ color: 'var(--text-secondary)' }}>Beautiful, simple e-commerce built for learning.</p>
        </div>
        <div>
          <h4>About</h4>
          <ul>
            <li><a href="#about">Our Story</a></li>
            <li><a href="#careers">Careers</a></li>
            <li><a href="#blog">Blog</a></li>
          </ul>
        </div>
        <div>
          <h4>Contact</h4>
          <ul>
            <li><a href="mailto:support@shopy.com">support@shopy.com</a></li>
            <li><a href="tel:+91000000000">+91 00000 00000</a></li>
            <li><a href="#help">Help Center</a></li>
          </ul>
        </div>
        <div>
          <h4>Social</h4>
          <ul>
            <li><a href="https://www.linkedin.com" target="_blank" rel="noreferrer">LinkedIn</a></li>
            <li><a href="https://twitter.com" target="_blank" rel="noreferrer">Twitter</a></li>
            <li><a href="https://github.com" target="_blank" rel="noreferrer">GitHub</a></li>
          </ul>
        </div>
      </div>
      <div className="container" style={{ marginTop: 'var(--spacing-lg)', borderTop: '1px solid var(--border-color)', paddingTop: 'var(--spacing-md)', textAlign: 'center' }}>
        <p>&copy; 2025 Shopy. All rights reserved from charangubbalass.</p>
      </div>
    </footer>
  );
};

export default Footer;
