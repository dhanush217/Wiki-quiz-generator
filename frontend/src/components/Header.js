import React from 'react';
import './Header.css';

const Header = () => {
  return (
    <header className="app-header">
      <div className="header-content">
        <h1 className="app-title">AI Wiki Quiz Generator</h1>
        <p className="app-subtitle">
          Transform Wikipedia articles into interactive quizzes using AI
        </p>
      </div>
    </header>
  );
};

export default Header;