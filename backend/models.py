"""
Database models for storing quiz data
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, JSON
from sqlalchemy.sql import func
from database import Base
import json

class Quiz(Base):
    """Database model for storing quiz data"""
    __tablename__ = "quizzes"
    
    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, unique=True, index=True, nullable=False)
    title = Column(String, nullable=False)
    summary = Column(Text, nullable=True)
    
    # Store key entities as JSON
    key_entities = Column(JSON, nullable=True)
    
    # Store sections as JSON array
    sections = Column(JSON, nullable=True)
    
    # Store quiz questions as JSON
    quiz_data = Column(JSON, nullable=False)
    
    # Store related topics as JSON array
    related_topics = Column(JSON, nullable=True)
    
    # Store raw HTML for reference
    raw_html = Column(Text, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Status tracking
    is_processing = Column(Boolean, default=False)
    error_message = Column(Text, nullable=True)
    
    def to_dict(self):
        """Convert model to dictionary for JSON response"""
        return {
            "id": self.id,
            "url": self.url,
            "title": self.title,
            "summary": self.summary,
            "key_entities": self.key_entities or {},
            "sections": self.sections or [],
            "quiz": self.quiz_data or [],
            "related_topics": self.related_topics or [],
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_processing": self.is_processing,
            "error_message": self.error_message
        }