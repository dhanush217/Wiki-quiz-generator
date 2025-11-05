import React, { useState } from 'react';
import './TakeQuizModal.css';
import LoadingSpinner from './LoadingSpinner';

const TakeQuizModal = ({ quiz, onClose }) => {
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);
  const [answers, setAnswers] = useState({});
  const [showResults, setShowResults] = useState(false);
  const [score, setScore] = useState(0);

  const questions = quiz.quiz || [];

  const handleAnswerSelect = (questionIndex, answer) => {
    setAnswers(prev => ({
      ...prev,
      [questionIndex]: answer
    }));
  };

  const calculateScore = () => {
    let correctCount = 0;
    questions.forEach((question, index) => {
      if (answers[index] === question.answer) {
        correctCount++;
      }
    });
    return correctCount;
  };

  const handleSubmitQuiz = () => {
    const finalScore = calculateScore();
    setScore(finalScore);
    setShowResults(true);
  };

  const handleRestart = () => {
    setAnswers({});
    setCurrentQuestionIndex(0);
    setShowResults(false);
    setScore(0);
  };

  const handleNext = () => {
    if (currentQuestionIndex < questions.length - 1) {
      setCurrentQuestionIndex(prev => prev + 1);
    }
  };

  const handlePrevious = () => {
    if (currentQuestionIndex > 0) {
      setCurrentQuestionIndex(prev => prev - 1);
    }
  };

  const isQuizComplete = questions.every((_, index) => answers[index] !== undefined);
  const currentQuestion = questions[currentQuestionIndex];
  const progress = ((currentQuestionIndex + 1) / questions.length) * 100;

  if (showResults) {
    return (
      <div className="modal-overlay" onClick={(e) => e.target === e.currentTarget && onClose()}>
        <div className="modal-container take-quiz-modal">
          <div className="quiz-results">
            <div className="results-header">
              <h2>Quiz Results</h2>
              <div className="score-display">
                <div className="score-number">{score}</div>
                <div className="score-total">out of {questions.length}</div>
                <div className="score-percentage">
                  {Math.round((score / questions.length) * 100)}%
                </div>
              </div>
            </div>

            <div className="results-summary">
              {score === questions.length && (
                <div className="perfect-score">🎉 Perfect Score! Excellent work!</div>
              )}
              {score >= questions.length * 0.8 && score < questions.length && (
                <div className="good-score">👍 Great job! You did very well!</div>
              )}
              {score >= questions.length * 0.6 && score < questions.length * 0.8 && (
                <div className="average-score">👌 Good effort! Room for improvement.</div>
              )}
              {score < questions.length * 0.6 && (
                <div className="needs-improvement">📚 Keep studying! You'll do better next time.</div>
              )}
            </div>

            <div className="results-actions">
              <button onClick={handleRestart} className="primary-button">
                Take Quiz Again
              </button>
              <button onClick={onClose} className="secondary-button">
                Close
              </button>
            </div>
          </div>
        </div>
      </div>
    );
  }

  if (!currentQuestion) {
    return null;
  }

  return (
    <div className="modal-overlay" onClick={(e) => e.target === e.currentTarget && onClose()}>
      <div className="modal-container take-quiz-modal">
        <div className="take-quiz-header">
          <div className="quiz-progress">
            <div className="progress-bar">
              <div 
                className="progress-fill" 
                style={{ width: `${progress}%` }}
              ></div>
            </div>
            <div className="progress-text">
              Question {currentQuestionIndex + 1} of {questions.length}
            </div>
          </div>
          <button className="close-button" onClick={onClose}>×</button>
        </div>

        <div className="take-quiz-content">
          <div className="question-display">
            <h3>{currentQuestion.question}</h3>
            
            <div className="options-list">
              {currentQuestion.options.map((option, index) => (
                <button
                  key={index}
                  className={`option-button ${
                    answers[currentQuestionIndex] === option ? 'selected' : ''
                  }`}
                  onClick={() => handleAnswerSelect(currentQuestionIndex, option)}
                >
                  <span className="option-letter">
                    {String.fromCharCode(65 + index)}
                  </span>
                  <span className="option-text">{option}</span>
                </button>
              ))}
            </div>
          </div>
        </div>

        <div className="take-quiz-footer">
          <div className="navigation-controls">
            <button
              onClick={handlePrevious}
              disabled={currentQuestionIndex === 0}
              className="nav-button"
            >
              Previous
            </button>
            
            <div className="question-indicator">
              {questions.map((_, index) => (
                <div
                  key={index}
                  className={`question-dot ${
                    index === currentQuestionIndex ? 'current' : ''
                  } ${answers[index] ? 'answered' : ''}`}
                />
              ))}
            </div>
            
            {currentQuestionIndex === questions.length - 1 ? (
              <button
                onClick={handleSubmitQuiz}
                disabled={!isQuizComplete}
                className="submit-button"
              >
                Submit Quiz
              </button>
            ) : (
              <button
                onClick={handleNext}
                className="nav-button"
              >
                Next
              </button>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default TakeQuizModal;