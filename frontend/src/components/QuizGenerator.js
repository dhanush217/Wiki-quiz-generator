import React, { useState } from 'react';
import axios from 'axios';
import './QuizGenerator.css';
import QuizDisplay from './QuizDisplay';
import LoadingSpinner from './LoadingSpinner';

const QuizGenerator = () => {
  const [url, setUrl] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [generatedQuiz, setGeneratedQuiz] = useState(null);
  const [error, setError] = useState('');
  const [validationStatus, setValidationStatus] = useState(null);
  const [isValidating, setIsValidating] = useState(false);

  const validateUrl = async (inputUrl) => {
    if (!inputUrl.trim()) {
      setValidationStatus(null);
      return;
    }

    setIsValidating(true);
    try {
      const response = await axios.post('/api/v1/validate-url', null, {
        params: { url: inputUrl }
      });
      setValidationStatus(response.data);
    } catch (err) {
      setValidationStatus({
        valid: false,
        message: 'Validation failed'
      });
    } finally {
      setIsValidating(false);
    }
  };

  const handleUrlChange = (e) => {
    const newUrl = e.target.value;
    setUrl(newUrl);
    setError('');
    
    // Auto-validate URL after user stops typing for 1 second
    if (newUrl.trim()) {
      clearTimeout(window.validationTimeout);
      window.validationTimeout = setTimeout(() => {
        validateUrl(newUrl);
      }, 1000);
    } else {
      setValidationStatus(null);
    }
  };

  const handleGenerateQuiz = async () => {
    if (!url.trim()) {
      setError('Please enter a Wikipedia URL');
      return;
    }

    if (!validationStatus || !validationStatus.valid) {
      setError('Please enter a valid Wikipedia URL');
      return;
    }

    setIsLoading(true);
    setError('');
    setGeneratedQuiz(null);

    try {
      const response = await axios.post('/api/v1/generate-quiz', null, {
        params: { url: url.trim() }
      });

      if (response.data.status === 'processing') {
        // Poll for completion
        pollForCompletion(response.data.id);
      } else {
        setGeneratedQuiz(response.data);
      }
    } catch (err) {
      console.error('Error generating quiz:', err);
      setError(err.response?.data?.detail || 'Failed to generate quiz. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  const pollForCompletion = async (quizId) => {
    const pollInterval = setInterval(async () => {
      try {
        const response = await axios.get(`/api/v1/quiz/${quizId}`);
        const quizData = response.data;

        if (!quizData.is_processing) {
          clearInterval(pollInterval);
          if (quizData.error_message) {
            setError(`Quiz generation failed: ${quizData.error_message}`);
          } else {
            setGeneratedQuiz(quizData);
          }
          setIsLoading(false);
        }
      } catch (err) {
        clearInterval(pollInterval);
        setError('Failed to check quiz status');
        setIsLoading(false);
      }
    }, 2000); // Poll every 2 seconds

    // Timeout after 2 minutes
    setTimeout(() => {
      clearInterval(pollInterval);
      if (isLoading) {
        setError('Quiz generation timed out. Please try again.');
        setIsLoading(false);
      }
    }, 120000);
  };

  const handleReset = () => {
    setUrl('');
    setGeneratedQuiz(null);
    setError('');
    setValidationStatus(null);
  };

  return (
    <div className="quiz-generator">
      <div className="generator-section">
        <h2>Generate Quiz from Wikipedia</h2>
        <p className="instruction-text">
          Enter a Wikipedia article URL to generate an interactive quiz with AI-powered questions.
        </p>

        <div className="input-section">
          <div className="url-input-container">
            <input
              type="url"
              value={url}
              onChange={handleUrlChange}
              placeholder="https://en.wikipedia.org/wiki/Alan_Turing"
              className={`url-input ${error ? 'error' : ''} ${
                validationStatus?.valid ? 'valid' : validationStatus?.valid === false ? 'invalid' : ''
              }`}
              disabled={isLoading}
            />
            {isValidating && (
              <div className="validation-indicator">
                <LoadingSpinner size="small" />
              </div>
            )}
            {validationStatus?.valid && (
              <div className="validation-indicator valid">✓</div>
            )}
            {validationStatus?.valid === false && (
              <div className="validation-indicator invalid">✗</div>
            )}
          </div>

          {validationStatus?.title && (
            <div className="url-preview">
              <strong>Article:</strong> {validationStatus.title}
            </div>
          )}

          {validationStatus?.message && (
            <div className={`validation-message ${
              validationStatus.valid ? 'valid' : 'invalid'
            }`}>
              {validationStatus.message}
            </div>
          )}

          {error && (
            <div className="error-message">
              {error}
            </div>
          )}

          <div className="button-section">
            <button
              onClick={handleGenerateQuiz}
              disabled={isLoading || !validationStatus?.valid}
              className="generate-button"
            >
              {isLoading ? (
                <>
                  <LoadingSpinner size="small" color="white" />
                  Generating Quiz...
                </>
              ) : (
                'Generate Quiz'
              )}
            </button>
            
            {(generatedQuiz || error) && (
              <button
                onClick={handleReset}
                disabled={isLoading}
                className="reset-button"
              >
                Start Over
              </button>
            )}
          </div>
        </div>
      </div>

      {generatedQuiz && (
        <div className="quiz-section">
          <QuizDisplay quiz={generatedQuiz} />
        </div>
      )}
    </div>
  );
};

export default QuizGenerator;