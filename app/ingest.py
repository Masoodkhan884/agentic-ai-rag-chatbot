from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

from app.vector_store import vector_store


def ingest_documents():
    # Load PDF
    loader = PyPDFLoader("data/agentic_ai_ebook.pdf")
    documents = loader.load()

    print(f"Loaded {len(documents)} pages")

    # Split into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(documents)

    print(f"Created {len(chunks)} chunks")

    # Add custom metadata BEFORE uploading
    for i, chunk in enumerate(chunks):
        chunk.metadata["chunk_id"] = i
        chunk.metadata["source"] = "agentic_ai_ebook.pdf"

    # Upload to Pinecone
    vector_store.add_documents(chunks)

    print("Upload completed successfully.")


if __name__ == "__main__":
    ingest_documents()