from pydantic import BaseModel
from typing import List, Dict, Any


class ChatRequest(BaseModel):
    question: str


class ChatResponse(BaseModel):
    answer: str
    confidence: float
    retrieved_chunks: List[str]
    scores: List[float]
    metadata: List[Dict[str, Any]]