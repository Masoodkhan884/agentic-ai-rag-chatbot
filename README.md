# 🤖 Agentic AI RAG Chatbot

A **Retrieval-Augmented Generation (RAG)** chatbot built using **LangGraph**, **Pinecone**, **Groq LLM**, **Sentence Transformers**, and **FastAPI**. The chatbot answers user questions **strictly based on the provided Agentic AI eBook** by retrieving the most relevant context from a vector database before generating a response.

This project was developed as part of an **AI Engineer Internship Technical Assessment**.

---

# 📌 Features

* 📄 PDF Knowledge Base Ingestion
* ✂️ Intelligent Text Chunking
* 🧠 Sentence Transformer Embeddings
* 📦 Pinecone Vector Database
* 🔍 Semantic Similarity Search
* 🔄 LangGraph-based RAG Workflow
* 🤖 Groq LLM Integration
* 🚀 FastAPI REST API
* 📊 Confidence Score
* 📑 Retrieved Context Chunks
* 📝 Request Logging
* ✅ Grounded Responses (No Hallucination)

---

# 🏗️ Architecture

```text
                    User
                      │
                      ▼
              FastAPI (/chat)
                      │
                      ▼
                 LangGraph
            ┌────────────────┐
            │ Retrieve Node  │
            └────────────────┘
                      │
                      ▼
              Pinecone Vector DB
                      │
                      ▼
          Relevant Context Chunks
                      │
                      ▼
             Generate Node
                      │
                      ▼
                 Groq LLM
                      │
                      ▼
                JSON Response
```

---

# 🛠️ Tech Stack

| Technology                        | Purpose                     |
| --------------------------------- | --------------------------- |
| Python                            | Programming Language        |
| LangGraph                         | RAG Workflow                |
| LangChain                         | LLM Framework               |
| Pinecone                          | Vector Database             |
| Groq                              | Large Language Model        |
| HuggingFace Sentence Transformers | Text Embeddings             |
| FastAPI                           | REST API                    |
| PyPDFLoader                       | PDF Processing              |
| RecursiveCharacterTextSplitter    | Text Chunking               |
| Pydantic                          | Request/Response Validation |

---

# 📂 Project Structure

```text
agentic-ai-rag-chatbot/
│
├── app/
│   ├── api.py
│   ├── config.py
│   ├── embeddings.py
│   ├── graph.py
│   ├── ingest.py
│   ├── llm.py
│   ├── logger.py
│   ├── prompts.py
│   ├── retriever.py
│   ├── schemas.py
│   ├── state.py
│   ├── vector_store.py
│   └── __init__.py
│
├── data/
│   └── agentic_ai_ebook.pdf
│
├── docs/
│   ├── architecture.png
│   ├── swagger.png
│   └── chat_example.png
│
├── tests/
│   ├── sample_queries.md
│   ├── test_graph.py
│   └── test_retriever.py
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/agentic-ai-rag-chatbot.git

cd agentic-ai-rag-chatbot
```

---

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv ebook
ebook\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv ebook

source ebook/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

```env
PINECONE_API_KEY=your_pinecone_api_key

PINECONE_INDEX_NAME=your_index_name

GROQ_API_KEY=your_groq_api_key
```

---

# 📥 Ingest the PDF

```bash
python -m app.ingest
```

This process will:

* Load the PDF
* Split the document into chunks
* Generate embeddings
* Upload vectors into Pinecone

---

# ▶️ Run the API

```bash
uvicorn main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

# 📡 API Endpoint

## POST `/chat`

### Request

```json
{
  "question": "What is Agentic AI?"
}
```

---

### Response

```json
{
  "answer": "Agentic AI refers to systems capable of autonomous decision-making and action in pursuit of specific objectives.",
  "confidence": 0.817,
  "retrieved_chunks": [
    "...",
    "..."
  ],
  "scores": [
    0.817,
    0.792
  ],
  "metadata": [
    {
      "page": 17,
      "source": "agentic_ai_ebook.pdf"
    }
  ]
}
```

---

# 🧪 Sample Queries

* What is Agentic AI?
* Explain autonomous agents.
* What are the characteristics of Agentic AI?
* Explain multi-agent systems.
* What are the core components of Agentic AI?
* How does Agentic AI differ from traditional AI?

---

# 📸 Screenshots

Add screenshots to the `docs/` folder.

### Swagger UI

```
docs/swagger.png
```

### Chat Response

```
docs/chat_example.png
```

### Architecture Diagram

```
docs/architecture.png
```

---

# 🧠 RAG Workflow

1. User submits a question.
2. LangGraph sends the query to the Retriever node.
3. Pinecone retrieves the most relevant document chunks.
4. Retrieved context is passed to the Generation node.
5. Groq LLM generates an answer using only the retrieved context.
6. API returns:

   * Final Answer
   * Retrieved Chunks
   * Similarity Scores
   * Confidence Score
   * Metadata

---

# 📊 Project Highlights

* Retrieval-Augmented Generation (RAG)
* LangGraph Workflow
* Pinecone Semantic Search
* FastAPI REST API
* Sentence Transformer Embeddings
* Grounded LLM Responses
* Confidence Score
* Logging
* Modular Project Structure
* Production-ready Design

---

# 🔮 Future Improvements

* Conversational Memory
* Streaming Responses
* Hybrid Search (Dense + Sparse)
* Multi-PDF Support
* Authentication & Rate Limiting
* Docker Deployment
* CI/CD Pipeline
* Frontend using React or Streamlit

---

# 👨‍💻 Author

**Masood Khan**

AI Engineer | Machine Learning | Generative AI | Agentic AI | RAG Systems

GitHub: https://github.com/Masoodkhan884

---

# 📄 License

This project is intended for educational purposes and technical assessment.

---

## ⭐ Acknowledgements

* LangChain
* LangGraph
* Pinecone
* Groq
* Hugging Face
* FastAPI
