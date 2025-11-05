import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './QuizModal.css';
import LoadingSpinner from './LoadingSpinner';
import QuizDisplay from './QuizDisplay';

const QuizModal = ({ quiz, onClose, onDelete }) => {
  const [fullQuizData, setFullQuizData] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchFullQuizData();
  }, [quiz.id]);

  const fetchFullQuizData = async () => {
    setIsLoading(true);
    setError('');
    
    try {
      const response = await axios.get(`/api/v1/history/${quiz.id}`);
      setFullQuizData(response.data);
    } catch (err) {
      console.error('Error fetching full quiz data:', err);
      setError('Failed to load quiz details');
    } finally {
      setIsLoading(false);
    }
  };

  const handleDelete = () => {
    if (window.confirm('Are you sure you want to delete this quiz? This action cannot be undone.')) {
      onDelete(quiz.id);
      onClose();
    }
  };

  const formatDate = (dateString) => {
    if (!dateString) return 'Unknown';
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const handleBackdropClick = (e) => {
    if (e.target === e.currentTarget) {
      onClose();
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Escape') {
      onClose();
    }
  };

  useEffect(() => {
    document.addEventListener('keydown', handleKeyDown);
    return () => document.removeEventListener('keydown', handleKeyDown);
  }, []);

  if (isLoading) {
    return (
      <div className="modal-overlay" onClick={handleBackdropClick}>
        <div className="modal-container">
          <div className="modal-loading">
            <LoadingSpinner />
            <p>Loading quiz details...</p>
          </div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="modal-overlay" onClick={handleBackdropClick}>
        <div className="modal-container">
          <div className="modal-header">
            <h2>Error</h2>
            <button className="close-button" onClick={onClose}>
              ×
            </button>
          </div>
          <div className="modal-content">
            <p className="error-message">{error}</p>
            <button onClick={onClose} className="primary-button">
              Close
            </button>
          </div>
        </div>
      </div>
    );
  }

  if (!fullQuizData) {
    return null;
  }

  return (
    <div className="modal-overlay" onClick={handleBackdropClick}>
      <div className="modal-container large">
        <div className="modal-header">
          <div className="modal-title-section">
            <h2>Quiz Details</h2>
            <div className="modal-meta">
              <span className="quiz-id">ID: {quiz.id}</span>
              <span className="quiz-date">Generated: {formatDate(fullQuizData.created_at)}</span>
            </div>
          </div>
          <div className="modal-actions">
            <button className="delete-button" onClick={handleDelete}>
              Delete Quiz
            </button>
            <button className="close-button" onClick={onClose}>
              ×
            </button>
          </div>
        </div>
        
        <div className="modal-content">
          <QuizDisplay quiz={fullQuizData} />
        </div>
        
        <div className="modal-footer">
          <button className="secondary-button" onClick={onClose}>
            Close
          </button>
        </div>
      </div>
    </div>
  );
};

export default QuizModal;