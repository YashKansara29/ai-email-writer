import os
import logging
from typing import Dict

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
import google.generativeai as genai
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

# 1. Setup Logging (Essential for production debugging)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 2. Configuration & Initialization
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    logger.error("GEMINI_API_KEY not found in environment variables.")
    # We don't crash immediately, but we'll handle it in the endpoint

genai.configure(api_key=GEMINI_API_KEY)

# Use a specific version for stability in production
MODEL_NAME = 'gemini-2.5-flash'
model = genai.GenerativeModel(MODEL_NAME)

app = FastAPI(
    title="AI Email Writer API",
    description="A professional service to generate high-quality emails using Google Gemini.",
    version="1.0.0"
)

# 3. Middleware Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Tip: In production, use your frontend URL (e.g., http://localhost:3000)
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

# 4. Data Models (Using Field for better validation/documentation)
class EmailRequest(BaseModel):
    topic: str = Field(..., min_length=5, description="The core subject or context of the email")
    tone: str = Field(default="Professional", description="The intended mood of the email")

    class Config:
        json_schema_extra = {
            "example": {
                "topic": "Resignation for Master's studies",
                "tone": "Grateful and Formal"
            }
        }

# 5. Core Logic with Error Handling
@app.post("/generate-email", status_code=status.HTTP_201_CREATED)
async def generate_email(request: EmailRequest) -> Dict[str, str]:
    """
    Generates a professional email based on the provided topic and tone.
    """
    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Server configuration error: API key missing."
        )

    # Context-aware prompting
    prompt = (
        f"Act as a professional communication expert.\n"
        f"Write an email about the following topic: '{request.topic}'.\n"
        f"Ensure the tone is '{request.tone}'.\n\n"
        f"Requirements:\n"
        f"- Clear, catchy subject line.\n"
        f"- Professional salutation and sign-off.\n"
        f"- Concise, error-free body text."
    )

    try:
        logger.info(f"Generating email for topic: {request.topic[:30]}...")
        response = model.generate_content(prompt)
        
        if not response.text:
            raise ValueError("Empty response from AI model")

        return {"email_content": response.text}

    except Exception as e:
        logger.error(f"Generation failed: {str(e)}")
        # Hide internal error details from the user for security, but log them for you
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail="Failed to generate email content. Please try again later."
        )

@app.get("/health")
def health_check():
    """Service status endpoint for monitoring."""
    return {"status": "healthy", "model": MODEL_NAME}