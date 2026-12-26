
import logging

from fastapi import APIRouter, HTTPException
from google.genai.errors import APIError

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.llm_service import generate_answer


router = APIRouter(prefix="/api", tags=["Chat"])
logger = logging.getLogger(__name__)


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:

        return generate_answer(
            question=question,
            category=request.category
        )

    except APIError as error:

        if error.code == 429:
            raise HTTPException(
                status_code=429,
                detail="AI usage limit reached. Please try again later."
            )

        logger.exception("Gemini API error")

        raise HTTPException(
            status_code=502,
            detail="AI service temporarily unavailable"
        )

    except Exception:

        logger.exception("Chat service error")

        raise HTTPException(
            status_code=500,
            detail="Unable to process your question"
        )
