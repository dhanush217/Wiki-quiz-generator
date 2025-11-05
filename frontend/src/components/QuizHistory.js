import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './QuizHistory.css';
import QuizModal from './QuizModal';
import LoadingSpinner from './LoadingSpinner';

const QuizHistory = () => {
  const [quizzes, setQuizzes] = useState([]);
  const [pagination, setPagination] = useState({});
  const [currentPage, setCurrentPage] = useState(1);
  const [isLoading, setIsLoading] = useState(true);
  const [selectedQuiz, setSelectedQuiz] = useState(null);
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState([]);
  const [isSearching, setIsSearching] = useState(false);

  const limit = 10;

  useEffect(() => {
    fetchQuizzes(currentPage);
  }, [currentPage]);

  const fetchQuizzes = async (page = 1) => {
    setIsLoading(true);
    try {
      const response = await axios.get('/api/v1/history', {
        params: { page, limit }
      });
      setQuizzes(response.data.quizzes);
      setPagination(response.data.pagination);
    } catch (error) {
      console.error('Error fetching quiz history:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const handleSearch = async (query) => {
    setSearchQuery(query);
    
    if (!query.trim()) {
      setSearchResults([]);
      return;
    }

    setIsSearching(true);
    try {
      const response = await axios.get('/api/v1/history/search', {
        params: { query, limit: 20 }
      });
      setSearchResults(response.data.results);
    } catch (error) {
      console.error('Error searching quizzes:', error);
      setSearchResults([]);
    } finally {
      setIsSearching(false);
    }
  };

  const handleDeleteQuiz = async (quizId) => {
    if (!window.confirm('Are you sure you want to delete this quiz?')) {
      return;
    }

    try {
      await axios.delete(`/api/v1/history/${quizId}`);
      
      // Refresh the current view
      if (searchQuery) {
        handleSearch(searchQuery);
      } else {
        fetchQuizzes(currentPage);
      }
      
      // Close modal if this quiz is being viewed
      if (selectedQuiz?.id === quizId) {
        setSelectedQuiz(null);
      }
    } catch (error) {
      console.error('Error deleting quiz:', error);
      alert('Failed to delete quiz. Please try again.');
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

  const getStatusBadge = (quiz) => {
    if (quiz.is_processing) {
      return <span className="status-badge processing">Processing...</span>;
    }
    if (quiz.has_error) {
      return <span className="status-badge error">Error</span>;
    }
    if (quiz.question_count > 0) {
      return <span className="status-badge completed">Completed</span>;
    }
    return <span className="status-badge pending">Pending</span>;
  };

  const displayQuizzes = searchQuery ? searchResults : quizzes;

  return (
    <div className="quiz-history">
      <div className="history-header">
        <h2>Quiz History</h2>
        <p>View and manage your previously generated quizzes</p>
      </div>

      <div className="search-section">
        <input
          type="text"
          value={searchQuery}
          onChange={(e) => handleSearch(e.target.value)}
          placeholder="Search by title or URL..."
          className="search-input"
        />
        {isSearching && (
          <div className="search-indicator">
            <LoadingSpinner size="small" />
          </div>
        )}
      </div>

      {searchQuery && (
        <div className="search-results-info">
          <p>
            {isSearching 
              ? 'Searching...' 
              : `Found ${searchResults.length} result(s) for "${searchQuery}"`
            }
          </p>
          <button 
            onClick={() => {
              setSearchQuery('');
              setSearchResults([]);
            }}
            className="clear-search-button"
          >
            Clear Search
          </button>
        </div>
      )}

      {isLoading ? (
        <div className="loading-container">
          <LoadingSpinner />
          <p>Loading quizzes...</p>
        </div>
      ) : displayQuizzes.length === 0 ? (
        <div className="empty-state">
          <h3>No quizzes found</h3>
          <p>
            {searchQuery 
              ? 'Try a different search term'
              : 'Generate your first quiz to get started!'
            }
          </p>
        </div>
      ) : (
        <>
          <div className="quizzes-table">
            <div className="table-header">
              <div className="table-cell">Title</div>
              <div className="table-cell">Questions</div>
              <div className="table-cell">Generated</div>
              <div className="table-cell">Status</div>
              <div className="table-cell">Actions</div>
            </div>
            
            {displayQuizzes.map((quiz) => (
              <div key={quiz.id} className="table-row">
                <div className="table-cell">
                  <div className="quiz-title">{quiz.title}</div>
                  <div className="quiz-url">{quiz.url}</div>
                </div>
                <div className="table-cell">
                  {quiz.question_count || 0}
                </div>
                <div className="table-cell">
                  {formatDate(quiz.created_at)}
                </div>
                <div className="table-cell">
                  {getStatusBadge(quiz)}
                </div>
                <div className="table-cell">
                  <button
                    onClick={() => setSelectedQuiz(quiz)}
                    className="action-button view-button"
                    disabled={quiz.is_processing}
                  >
                    View Details
                  </button>
                  <button
                    onClick={() => handleDeleteQuiz(quiz.id)}
                    className="action-button delete-button"
                    disabled={quiz.is_processing}
                  >
                    Delete
                  </button>
                </div>
              </div>
            ))}
          </div>

          {!searchQuery && pagination.total_pages > 1 && (
            <div className="pagination">
              <button
                onClick={() => setCurrentPage(prev => Math.max(1, prev - 1))}
                disabled={!pagination.has_prev}
                className="pagination-button"
              >
                Previous
              </button>
              
              <div className="pagination-info">
                Page {pagination.page} of {pagination.total_pages}
              </div>
              
              <button
                onClick={() => setCurrentPage(prev => Math.min(pagination.total_pages, prev + 1))}
                disabled={!pagination.has_next}
                className="pagination-button"
              >
                Next
              </button>
            </div>
          )}
        </>
      )}

      {selectedQuiz && (
        <QuizModal
          quiz={selectedQuiz}
          onClose={() => setSelectedQuiz(null)}
          onDelete={handleDeleteQuiz}
        />
      )}
    </div>
  );
};

export default QuizHistory;