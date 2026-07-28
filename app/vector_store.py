from pinecone import Pinecone
from langchain_pinecone import PineconeVectorStore

from app.config import (
    PINECONE_API_KEY,
    PINECONE_INDEX_NAME,
)

from app.embeddings import embedding_model

pc = Pinecone(api_key=PINECONE_API_KEY)

index = pc.Index(PINECONE_INDEX_NAME)

vector_store = PineconeVectorStore(
    index=index,
    embedding=embedding_model
)