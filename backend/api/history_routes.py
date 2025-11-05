"""
API routes for quiz history and retrieval functionality
"""

from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc, func
from typing import Dict, Any, List, Optional
import logging

# Import dependencies
from database import get_db
from models import Quiz

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize router
history_router = APIRouter()

@history_router.get("/history")
async def get_quiz_history(
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(10, ge=1, le=50, description="Items per page"),
    db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """
    Get paginated quiz history
    
    - **page**: Page number (default: 1)
    - **limit**: Items per page (default: 10, max: 50)
    - Returns: List of quiz summaries with pagination info
    """
    try:
        # Calculate offset
        offset = (page - 1) * limit
        
        # Get total count
        total_count = db.query(func.count(Quiz.id)).scalar()
        
        # Get quizzes with pagination
        quizzes = db.query(Quiz)\
            .order_by(desc(Quiz.created_at))\
            .offset(offset)\
            .limit(limit)\
            .all()
        
        # Convert to summary format
        quiz_summaries = []
        for quiz in quizzes:
            summary = {
                "id": quiz.id,
                "url": quiz.url,
                "title": quiz.title,
                "created_at": quiz.created_at.isoformat() if quiz.created_at else None,
                "question_count": len(quiz.quiz_data) if quiz.quiz_data else 0,
                "is_processing": quiz.is_processing,
                "has_error": bool(quiz.error_message)
            }
            quiz_summaries.append(summary)
        
        # Calculate pagination info
        total_pages = (total_count + limit - 1) // limit
        
        return {
            "quizzes": quiz_summaries,
            "pagination": {
                "page": page,
                "limit": limit,
                "total_count": total_count,
                "total_pages": total_pages,
                "has_next": page < total_pages,
                "has_prev": page > 1
            }
        }
        
    except Exception as e:
        logger.error(f"Error retrieving quiz history: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to retrieve history: {str(e)}")

@history_router.get("/history/{quiz_id}")
async def get_quiz_details(
    quiz_id: int,
    db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """
    Get complete quiz details by ID
    
    - **quiz_id**: Quiz record ID
    - Returns: Complete quiz data with all details
    """
    try:
        quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
        if not quiz:
            raise HTTPException(status_code=404, detail="Quiz not found")
        
        return quiz.to_dict()
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving quiz details {quiz_id}: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to retrieve quiz details: {str(e)}")

@history_router.delete("/history/{quiz_id}")
async def delete_quiz(
    quiz_id: int,
    db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """
    Delete quiz record
    
    - **quiz_id**: Quiz record ID to delete
    - Returns: Success message
    """
    try:
        quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
        if not quiz:
            raise HTTPException(status_code=404, detail="Quiz not found")
        
        db.delete(quiz)
        db.commit()
        
        return {"message": "Quiz deleted successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting quiz {quiz_id}: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to delete quiz: {str(e)}")

@history_router.get("/history/search")
async def search_quizzes(
    query: str = Query(..., description="Search query for title or URL"),
    limit: int = Query(10, ge=1, le=50, description="Maximum results to return"),
    db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """
    Search quizzes by title or URL
    
    - **query**: Search term
    - **limit**: Maximum results (default: 10)
    - Returns: Matching quiz summaries
    """
    try:
        if not query.strip():
            raise HTTPException(status_code=400, detail="Search query cannot be empty")
        
        # Search in title and URL
        quizzes = db.query(Quiz)\
            .filter(
                (Quiz.title.ilike(f"%{query}%")) |
                (Quiz.url.ilike(f"%{query}%"))
            )\
            .order_by(desc(Quiz.created_at))\
            .limit(limit)\
            .all()
        
        # Convert to summary format
        results = []
        for quiz in quizzes:
            summary = {
                "id": quiz.id,
                "url": quiz.url,
                "title": quiz.title,
                "created_at": quiz.created_at.isoformat() if quiz.created_at else None,
                "question_count": len(quiz.quiz_data) if quiz.quiz_data else 0,
                "is_processing": quiz.is_processing,
                "has_error": bool(quiz.error_message)
            }
            results.append(summary)
        
        return {
            "results": results,
            "query": query,
            "total_found": len(results)
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error searching quizzes with query '{query}': {e}")
        raise HTTPException(status_code=500, detail=f"Failed to search quizzes: {str(e)}")

@history_router.get("/stats")
async def get_quiz_stats(
    db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """
    Get quiz statistics
    
    - Returns: Statistics about quiz generation
    """
    try:
        # Get basic counts
        total_quizzes = db.query(func.count(Quiz.id)).scalar()
        processing_quizzes = db.query(func.count(Quiz.id)).filter(Quiz.is_processing == True).scalar()
        completed_quizzes = db.query(func.count(Quiz.id)).filter(
            Quiz.is_processing == False, 
            Quiz.quiz_data.isnot(None)
        ).scalar()
        error_quizzes = db.query(func.count(Quiz.id)).filter(
            Quiz.error_message.isnot(None)
        ).scalar()
        
        # Get recent activity (last 7 days)
        from datetime import datetime, timedelta
        week_ago = datetime.utcnow() - timedelta(days=7)
        recent_quizzes = db.query(func.count(Quiz.id)).filter(
            Quiz.created_at >= week_ago
        ).scalar()
        
        return {
            "total_quizzes": total_quizzes,
            "processing_quizzes": processing_quizzes,
            "completed_quizzes": completed_quizzes,
            "error_quizzes": error_quizzes,
            "recent_quizzes_7days": recent_quizzes,
            "success_rate": (completed_quizzes / total_quizzes * 100) if total_quizzes > 0 else 0
        }
        
    except Exception as e:
        logger.error(f"Error retrieving quiz stats: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to retrieve statistics: {str(e)}")