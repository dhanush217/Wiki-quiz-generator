"""
API routes for quiz generation functionality
"""

from fastapi import APIRouter, HTTPException, Depends, BackgroundTasks
from sqlalchemy.orm import Session
from typing import Dict, Any
import logging

# Import dependencies
from database import get_db
from models import Quiz
from scraper import WikipediaScraper
from llm_service import LLMService

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize router
quiz_router = APIRouter()

# Initialize services
scraper = WikipediaScraper()
llm_service = LLMService()

@quiz_router.post("/generate-quiz")
async def generate_quiz(
    background_tasks: BackgroundTasks,
    url: str,
    db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """
    Generate quiz from Wikipedia URL
    
    - **url**: Wikipedia article URL
    - Returns: Quiz data with questions and related topics
    """
    try:
        # Check if quiz already exists for this URL
        existing_quiz = db.query(Quiz).filter(Quiz.url == url).first()
        if existing_quiz and existing_quiz.quiz_data:
            logger.info(f"Quiz already exists for URL: {url}")
            return existing_quiz.to_dict()
        
        # Validate URL format
        if not scraper.is_valid_wikipedia_url(url):
            raise HTTPException(
                status_code=400, 
                detail="Invalid Wikipedia URL format. Please provide a valid Wikipedia article URL."
            )
        
        # Create new quiz record with processing status
        quiz_record = Quiz(
            url=url,
            is_processing=True,
            title="Processing..."
        )
        db.add(quiz_record)
        db.commit()
        db.refresh(quiz_record)
        
        # Add background task for processing
        background_tasks.add_task(
            process_quiz_background, 
            quiz_record.id, 
            url, 
            db
        )
        
        return {
            "id": quiz_record.id,
            "message": "Quiz generation started. This may take a few moments.",
            "status": "processing",
            "url": url
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error initiating quiz generation: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to start quiz generation: {str(e)}")

@quiz_router.get("/quiz/{quiz_id}")
async def get_quiz(
    quiz_id: int,
    db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """
    Get quiz by ID
    
    - **quiz_id**: Quiz record ID
    - Returns: Complete quiz data
    """
    try:
        quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
        if not quiz:
            raise HTTPException(status_code=404, detail="Quiz not found")
        
        return quiz.to_dict()
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving quiz {quiz_id}: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to retrieve quiz: {str(e)}")

@quiz_router.post("/validate-url")
async def validate_wikipedia_url(url: str) -> Dict[str, Any]:
    """
    Validate Wikipedia URL and extract preview information
    
    - **url**: Wikipedia URL to validate
    - Returns: Validation status and preview data
    """
    try:
        # Check URL format
        is_valid = scraper.is_valid_wikipedia_url(url)
        
        if not is_valid:
            return {
                "valid": False,
                "message": "Invalid Wikipedia URL format"
            }
        
        # Extract title for preview
        title = scraper.extract_article_title(url)
        
        return {
            "valid": True,
            "title": title,
            "message": "Valid Wikipedia URL"
        }
        
    except Exception as e:
        logger.error(f"Error validating URL {url}: {e}")
        return {
            "valid": False,
            "message": f"Error validating URL: {str(e)}"
        }

async def process_quiz_background(quiz_id: int, url: str, db: Session):
    """
    Background task to process quiz generation
    """
    try:
        logger.info(f"Starting background processing for quiz {quiz_id}")
        
        # Get the quiz record
        quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
        if not quiz:
            logger.error(f"Quiz record {quiz_id} not found")
            return
        
        # Step 1: Scrape Wikipedia article
        logger.info(f"Scraping article for quiz {quiz_id}")
        article_data = scraper.scrape_article(url)
        
        # Update quiz record with scraped data
        quiz.title = article_data["title"]
        quiz.summary = article_data["summary"]
        quiz.key_entities = article_data["key_entities"]
        quiz.sections = article_data["sections"]
        quiz.raw_html = article_data["raw_html"]
        
        # Step 2: Generate quiz using LLM
        logger.info(f"Generating quiz questions for quiz {quiz_id}")
        quiz_data = llm_service.generate_quiz(article_data)
        
        # Validate generated quiz
        if not llm_service.validate_quiz(quiz_data):
            raise ValueError("Generated quiz validation failed")
        
        # Update quiz record with generated data
        quiz.quiz_data = quiz_data["quiz"]
        quiz.related_topics = quiz_data["related_topics"]
        quiz.is_processing = False
        quiz.error_message = None
        
        db.commit()
        logger.info(f"Successfully completed quiz generation for {quiz_id}")
        
    except Exception as e:
        logger.error(f"Error processing quiz {quiz_id}: {e}")
        
        # Update quiz record with error
        quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
        if quiz:
            quiz.is_processing = False
            quiz.error_message = str(e)
            db.commit()