
from pydantic import BaseModel, Field
from typing import Optional


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    category: Optional[str] = None


class Source(BaseModel):
    citation_id: int
    source: str
    page: int
    category: str
    similarity: float


class ChatResponse(BaseModel):
    answer: str
    sources: list[Source]
