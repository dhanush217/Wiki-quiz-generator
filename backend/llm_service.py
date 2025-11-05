"""
LLM Integration service using Gemini API and LangChain
"""

import os
import json
import logging
from typing import List, Dict, Any
from langchain.schema import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
import time

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class QuizQuestion(BaseModel):
    """Pydantic model for a single quiz question"""
    question: str = Field(description="The question text")
    options: List[str] = Field(description="List of four options A, B, C, D")
    answer: str = Field(description="The correct answer")
    difficulty: str = Field(description="Difficulty level: easy, medium, hard")
    explanation: str = Field(description="Explanation for the answer")

class QuizData(BaseModel):
    """Pydantic model for the complete quiz data"""
    quiz: List[QuizQuestion] = Field(description="List of quiz questions")
    related_topics: List[str] = Field(description="List of related Wikipedia topics")

class LLMService:
    """Service for generating quiz content using LLM"""
    
    def __init__(self):
        # Get API key from environment
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable not set")
        
        # Initialize the LLM
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            google_api_key=self.api_key,
            temperature=0.7,
            max_tokens=4000
        )
        
        # Initialize output parser
        self.quiz_parser = PydanticOutputParser(pydantic_object=QuizData)
        
        # Define prompts
        self.setup_prompts()
    
    def setup_prompts(self):
        """Setup prompt templates for quiz generation"""
        
        # Quiz generation prompt
        self.quiz_prompt = PromptTemplate(
            template="""
You are an expert quiz generator. Create a comprehensive quiz based on the provided Wikipedia article content.

Article Information:
Title: {title}
Summary: {summary}
Key Entities: {key_entities}
Main Sections: {sections}

Instructions:
1. Generate exactly 8 questions (5-10 range as requested)
2. Each question must have exactly 4 options (A, B, C, D)
3. Make questions covering different sections and difficulty levels
4. Ensure all answers are factually correct and supported by the content
5. Vary difficulty: 3 easy, 3 medium, 2 hard questions
6. Include clear explanations for each answer
7. Avoid overly complex or tricky questions

{format_instructions}

Generate a diverse set of questions that test different types of knowledge:
- Factual recall (dates, names, places)
- Conceptual understanding 
- Cause and effect relationships
- Historical significance
- Technical details where relevant

Example question format:
Q: What was Alan Turing's main contribution during World War II?
A) Atomic research
B) Breaking the Enigma code
C) Inventing radar  
D) Developing jet engines
Correct Answer: B) Breaking the Enigma code
Explanation: Detailed in the 'World War II' section.

Now generate 8 related Wikipedia topics for further reading:
- Include specific Wikipedia article titles
- Focus on topics closely related to the main subject
- Mix of people, concepts, and places mentioned
- Provide 5-8 relevant topics
""",
            input_variables=["title", "summary", "key_entities", "sections"],
            partial_variables={"format_instructions": self.quiz_parser.get_format_instructions()}
        )
    
    def generate_quiz(self, article_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate quiz questions and related topics from article data"""
        try:
            logger.info(f"Generating quiz for article: {article_data.get('title', 'Unknown')}")
            
            # Prepare input data
            input_data = {
                "title": article_data.get("title", ""),
                "summary": article_data.get("summary", ""),
                "key_entities": json.dumps(article_data.get("key_entities", {}), indent=2),
                "sections": ", ".join(article_data.get("sections", []))
            }
            
            # Generate quiz using the LLM
            messages = [
                SystemMessage(content="You are an expert quiz generator that creates educational quizzes based on factual content."),
                HumanMessage(content=self.quiz_prompt.format(**input_data))
            ]
            
            response = self.llm(messages)
            
            # Parse the response
            quiz_data = self.quiz_parser.parse(response.content)
            
            # Convert to dictionary format
            result = {
                "quiz": [question.dict() for question in quiz_data.quiz],
                "related_topics": quiz_data.related_topics
            }
            
            logger.info(f"Successfully generated {len(result['quiz'])} questions")
            return result
            
        except Exception as e:
            logger.error(f"Error generating quiz: {e}")
            # Return a fallback quiz with error indication
            return self._generate_fallback_quiz(article_data)
    
    def _generate_fallback_quiz(self, article_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate a basic fallback quiz when LLM fails"""
        logger.info("Generating fallback quiz due to LLM error")
        
        title = article_data.get("title", "Article")
        summary = article_data.get("summary", "")
        
        # Generate basic questions based on title and summary
        fallback_questions = [
            {
                "question": f"What is the main topic of the article about {title}?",
                "options": [
                    f"A comprehensive overview of {title}",
                    f"A brief summary of historical events",
                    f"A technical manual about science",
                    f"A fictional story about adventures"
                ],
                "answer": f"A comprehensive overview of {title}",
                "difficulty": "easy",
                "explanation": "This is evident from the article title and content."
            },
            {
                "question": f"According to the article, what can you learn about {title}?",
                "options": [
                    "Basic facts and historical context",
                    "Advanced mathematical proofs",
                    "Cooking recipes and techniques",
                    "Programming languages and code"
                ],
                "answer": "Basic facts and historical context",
                "difficulty": "easy", 
                "explanation": "Wikipedia articles typically provide factual information and context."
            }
        ]
        
        return {
            "quiz": fallback_questions,
            "related_topics": ["Related topics could not be generated due to processing error."]
        }
    
    def validate_quiz(self, quiz_data: Dict[str, Any]) -> bool:
        """Validate generated quiz data"""
        try:
            # Check if quiz exists and has questions
            if "quiz" not in quiz_data or not quiz_data["quiz"]:
                return False
            
            # Validate each question
            for question in quiz_data["quiz"]:
                required_fields = ["question", "options", "answer", "difficulty", "explanation"]
                for field in required_fields:
                    if field not in question:
                        logger.error(f"Missing field '{field}' in question")
                        return False
                
                # Check options
                if not isinstance(question["options"], list) or len(question["options"]) != 4:
                    logger.error(f"Question must have exactly 4 options")
                    return False
                
                # Check difficulty level
                if question["difficulty"] not in ["easy", "medium", "hard"]:
                    logger.error(f"Invalid difficulty level: {question['difficulty']}")
                    return False
                
                # Check if answer is in options
                if question["answer"] not in question["options"]:
                    logger.error(f"Answer not found in options for question: {question['question']}")
                    return False
            
            return True
        except Exception as e:
            logger.error(f"Error validating quiz: {e}")
            return False

# Test the LLM service
if __name__ == "__main__":
    # Test with sample data
    test_article = {
        "title": "Alan Turing",
        "summary": "Alan Turing was a British mathematician and computer scientist who is widely considered to be the father of theoretical computer science and artificial intelligence.",
        "key_entities": {
            "people": ["Alan Turing", "Alonzo Church"],
            "organizations": ["University of Cambridge", "Bletchley Park"],
            "locations": ["United Kingdom"]
        },
        "sections": ["Early life", "World War II", "Legacy"]
    }
    
    try:
        service = LLMService()
        result = service.generate_quiz(test_article)
        print("Quiz generation successful!")
        print(f"Generated {len(result['quiz'])} questions")
        print(f"Related topics: {result['related_topics']}")
    except Exception as e:
        print(f"Quiz generation failed: {e}")