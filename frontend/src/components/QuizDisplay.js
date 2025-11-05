import React, { useState } from 'react';
import './QuizDisplay.css';
import TakeQuizModal from './TakeQuizModal';

const QuizDisplay = ({ quiz }) => {
  const [showTakeQuiz, setShowTakeQuiz] = useState(false);

  const getDifficultyColor = (difficulty) => {
    switch (difficulty.toLowerCase()) {
      case 'easy':
        return 'difficulty-easy';
      case 'medium':
        return 'difficulty-medium';
      case 'hard':
        return 'difficulty-hard';
      default:
        return 'difficulty-easy';
    }
  };

  const formatDate = (dateString) => {
    if (!dateString) return 'Unknown';
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  if (!quiz) {
    return null;
  }

  return (
    <div className="quiz-display">
      <div className="quiz-header">
        <h2>{quiz.title}</h2>
        <div className="quiz-meta">
          <span className="quiz-date">
            Generated: {formatDate(quiz.created_at)}
          </span>
          <span className="question-count">
            {quiz.quiz?.length || 0} Questions
          </span>
        </div>
      </div>

      {quiz.summary && (
        <div className="quiz-summary">
          <h3>Article Summary</h3>
          <p>{quiz.summary}</p>
        </div>
      )}

      {quiz.key_entities && Object.keys(quiz.key_entities).length > 0 && (
        <div className="key-entities">
          <h3>Key Entities</h3>
          {Object.entries(quiz.key_entities).map(([type, entities]) => (
            entities.length > 0 && (
              <div key={type} className="entity-group">
                <h4>{type.charAt(0).toUpperCase() + type.slice(1)}</h4>
                <div className="entity-list">
                  {entities.map((entity, index) => (
                    <span key={index} className="entity-tag">
                      {entity}
                    </span>
                  ))}
                </div>
              </div>
            )
          ))}
        </div>
      )}

      {quiz.sections && quiz.sections.length > 0 && (
        <div className="quiz-sections">
          <h3>Main Sections</h3>
          <div className="section-list">
            {quiz.sections.map((section, index) => (
              <span key={index} className="section-tag">
                {section}
              </span>
            ))}
          </div>
        </div>
      )}

      {quiz.quiz && quiz.quiz.length > 0 && (
        <div className="quiz-questions">
          <div className="quiz-questions-header">
            <h3>Quiz Questions</h3>
            <button 
              className="take-quiz-button"
              onClick={() => setShowTakeQuiz(true)}
            >
              Take Quiz Mode
            </button>
          </div>
          
          <div className="questions-list">
            {quiz.quiz.map((question, index) => (
              <div key={index} className="question-card">
                <div className="question-header">
                  <span className="question-number">Q{index + 1}</span>
                  <span className={`difficulty-badge ${getDifficultyColor(question.difficulty)}`}>
                    {question.difficulty}
                  </span>
                </div>
                
                <div className="question-text">
                  {question.question}
                </div>
                
                <div className="question-options">
                  {question.options.map((option, optionIndex) => (
                    <div 
                      key={optionIndex} 
                      className={`option ${
                        option === question.answer ? 'correct-answer' : ''
                      }`}
                    >
                      <span className="option-letter">
                        {String.fromCharCode(65 + optionIndex)}
                      </span>
                      <span className="option-text">{option}</span>
                    </div>
                  ))}
                </div>
                
                <div className="question-explanation">
                  <strong>Explanation:</strong> {question.explanation}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {quiz.related_topics && quiz.related_topics.length > 0 && (
        <div className="related-topics">
          <h3>Related Wikipedia Topics</h3>
          <div className="topics-list">
            {quiz.related_topics.map((topic, index) => (
              <div key={index} className="topic-item">
                <span className="topic-link">{topic}</span>
              </div>
            ))}
          </div>
        </div>
      )}

      {showTakeQuiz && (
        <TakeQuizModal 
          quiz={quiz} 
          onClose={() => setShowTakeQuiz(false)} 
        />
      )}
    </div>
  );
};

export default QuizDisplay;