from fastapi import APIRouter, HTTPException

from app.schemas import ChatRequest, ChatResponse
from app.graph import rag_graph
from app.logger import logger

router = APIRouter()


@router.get("/")
def health():
    return {
        "status": "healthy",
        "application": "Agentic AI RAG Chatbot",
        "version": "1.0.0",
        "vector_database": "Pinecone",
        "workflow": "LangGraph",
        "llm": "Groq"
    }


@router.post(
    "/chat",
    response_model=ChatResponse
)
def chat(request: ChatRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:

        logger.info(f"Question: {request.question}")

        result = rag_graph.invoke(
            {
                "question": request.question
            }
        )

        confidence = max(result["scores"]) if result["scores"] else 0.0

        logger.info(f"Confidence Score: {confidence:.3f}")

        return ChatResponse(
            answer=result["answer"],
            confidence=confidence,
            retrieved_chunks=result["retrieved_chunks"],
            scores=result["scores"],
            metadata=result["metadata"],
        )

    except Exception as e:

        logger.exception("Error while processing request")

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )