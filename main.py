from fastapi import FastAPI

from app.api import router

app = FastAPI(
    title="Agentic AI RAG Chatbot",
    version="1.0.0",
    description="RAG chatbot built with LangGraph and Pinecone.",
    contact={
        "name": "Masood Khan"
    },
    license_info={
        "name": "MIT"
    }
)

app.include_router(router)