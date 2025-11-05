"""
DeepKlarity Technologies - AI Wiki Quiz Generator
FastAPI Backend Application

Main application file that sets up the FastAPI server,
database connections, and API routes.
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
import os
import uvicorn
from dotenv import load_dotenv

# Import database and models
from database import get_db, engine
from models import Base, Quiz

# Import API routers
from api.routes import quiz_router
from api.history_routes import history_router

# Load environment variables
load_dotenv()

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="AI Wiki Quiz Generator",
    description="Backend API for generating quizzes from Wikipedia articles",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(quiz_router, prefix="/api/v1", tags=["quiz"])
app.include_router(history_router, prefix="/api/v1", tags=["history"])

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "AI Wiki Quiz Generator API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check(db: Session = Depends(get_db)):
    """Health check with database connection test"""
    try:
        # Test database connection
        db.execute("SELECT 1")
        return {
            "status": "healthy",
            "database": "connected",
            "api": "running"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database connection failed: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )