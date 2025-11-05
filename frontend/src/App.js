import React, { useState } from 'react';
import './App.css';
import QuizGenerator from './components/QuizGenerator';
import QuizHistory from './components/QuizHistory';
import Header from './components/Header';

function App() {
  const [activeTab, setActiveTab] = useState('generate');

  const renderTabContent = () => {
    switch (activeTab) {
      case 'generate':
        return <QuizGenerator />;
      case 'history':
        return <QuizHistory />;
      default:
        return <QuizGenerator />;
    }
  };

  return (
    <div className="App">
      <Header />
      
      <div className="container">
        <div className="tab-container">
          <div className="tab-buttons">
            <button 
              className={`tab-button ${activeTab === 'generate' ? 'active' : ''}`}
              onClick={() => setActiveTab('generate')}
            >
              Generate Quiz
            </button>
            <button 
              className={`tab-button ${activeTab === 'history' ? 'active' : ''}`}
              onClick={() => setActiveTab('history')}
            >
              Past Quizzes
            </button>
          </div>
          
          <div className="tab-content">
            {renderTabContent()}
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;