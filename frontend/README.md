
# FinBase AI Customer Support Assistant

An AI-powered FinTech customer support application
developed as part of the ARTH Python Full Stack
Developer Assignment.

## Developer

- Name: Gaurav N Ubale
- Education: B.E. Information Science and Engineering
- Graduation Year: 2026

## Project Overview

FinBase is a Retrieval-Augmented Generation (RAG)
based customer support assistant designed to answer
banking and financial service questions using six
FinBase PDF knowledge documents.

The application retrieves relevant document content
and uses Google Gemini to generate contextual answers
with source references and page numbers.

## Features

- AI-powered customer support chatbot
- PDF document extraction and preprocessing
- Semantic text chunking
- Gemini vector embeddings
- Persistent SQLite vector storage
- Cosine similarity-based document retrieval
- Document-grounded answer generation
- PDF source citations and page numbers
- Responsive React user interface
- Banking category suggestions
- API error handling
- Evaluation framework
- Prompt injection mitigation

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, Vite, CSS |
| Backend | Python 3.11, FastAPI |
| PDF Extraction | PyMuPDF |
| Text Chunking | LangChain Text Splitters |
| Embeddings | Google Gemini Embedding |
| Database | SQLite |
| Retrieval | Cosine Similarity |
| LLM | Google Gemini |
| API Testing | Swagger UI |
| Evaluation | Python, HTTPX |
| Version Control | Git and GitHub |

## System Architecture

Customer Question
        |
        v
React Frontend
        |
        v
FastAPI REST API
        |
        v
Gemini Query Embedding
        |
        v
SQLite Vector Database
        |
        v
Cosine Similarity Search
        |
        v
Top 4 Relevant Document Chunks
        |
        v
Gemini Answer Generation
        |
        v
Answer with PDF Source Citations

## Knowledge Base

The application uses six PDF datasets covering:

1. Fixed Deposits and Wealth Management
2. Payments, UPI and Refunds
3. Credit Cards
4. Savings Accounts and Banking
5. Personal Loans
6. KYC, Compliance and Security

## Project Structure

    finbase-customer-support-assistant/
    |-- backend/
    |   |-- app/
    |   |   |-- routes/
    |   |   |-- schemas/
    |   |   |-- services/
    |   |   |   |-- document_loader.py
    |   |   |   |-- preprocessing.py
    |   |   |   |-- chunking.py
    |   |   |   |-- embeddings.py
    |   |   |   |-- vector_store.py
    |   |   |   |-- retriever.py
    |   |   |   |-- llm_service.py
    |   |   |-- evaluation/
    |   |   |-- main.py
    |   |-- vector_store/
    |   |-- requirements.txt
    |-- data/
    |-- frontend/
    |-- .gitignore
    |-- README.md

## Installation and Setup

### Prerequisites

- Python 3.11
- Node.js
- npm
- Git
- Gemini API Key

### Backend Setup

Navigate to the backend directory:

    cd backend

Create a virtual environment:

    python -m venv venv311

Activate the environment on Windows:

    .\venv311\Scripts\Activate.ps1

Install dependencies:

    pip install -r requirements.txt

Create a .env file inside the backend directory:

    GEMINI_API_KEY=your_api_key_here

Place the authorized PDF datasets inside the
root data directory.

Build the vector database:

    python -m app.services.vector_store

Start the FastAPI server:

    python -m uvicorn app.main:app --reload

Backend URL:

    http://127.0.0.1:8000

Swagger API Documentation:

    http://127.0.0.1:8000/docs

### Frontend Setup

Open a separate terminal:

    cd frontend
    npm install
    npm run dev

Frontend URL:

    http://localhost:5173

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application welcome |
| GET | /health | Backend health status |
| POST | /api/chat | Customer support query |

## Example API Request

    {
        "question": "What are the fixed deposit interest rates?"
    }

## RAG Implementation

1. Extract text from PDF documents.
2. Clean and normalize extracted text.
3. Divide text into 700-character chunks with a
   target overlap of 100 characters.
4. Generate 768-dimensional Gemini embeddings.
5. Store embeddings and metadata in SQLite.
6. Convert customer questions into query embeddings.
7. Retrieve the top four chunks using cosine similarity.
8. Generate contextual answers using Gemini.
9. Return supporting PDF references and page numbers.

## Evaluation

The project includes 24 preliminary evaluation
questions covering banking topics, unsupported
queries and prompt injection attempts.

The evaluation framework records:

- Successful and failed requests
- Expected source matching
- Generated answers
- Document citations
- Response times

Run the evaluation after completing database
indexing and starting the backend:

    python -m app.evaluation.evaluate

Final retrieval metrics and answer accuracy
results are pending verification.

## Technical Challenges and Solutions

Windows Application Control blocked native
dependencies required by PyTorch and ChromaDB.

To address these compatibility issues:

- Gemini embeddings replaced the local
  Sentence Transformer model.
- SQLite replaced ChromaDB for persistent
  vector storage.
- Cosine similarity was implemented in Python.
- Batch processing delays were introduced
  to manage API rate limits.
- Incremental indexing allows previously stored
  embeddings to be reused.

These changes preserve the core RAG architecture
without disabling Windows security.

## Security

- API keys are stored in environment variables.
- Secret files are excluded using .gitignore.
- SQL queries use parameterized inputs.
- Customer inputs are validated.
- Retrieved documents are treated as reference data.
- The assistant is instructed not to request
  passwords, PINs or OTPs.

## Current Limitations

- Requires internet access for Gemini API requests.
- API usage is subject to provider quotas.
- SQLite similarity search is intended for
  relatively small document collections.
- Multi-turn conversational context is not implemented.
- Generated financial answers require validation.

## Deployment

Public application URL: Pending

GitHub repository URL: Pending

Demonstration video URL: Pending

## Future Enhancements

- Conversation history
- Hybrid keyword and semantic search
- Advanced retrieval evaluation
- Multilingual customer support
- Scalable vector database integration
- Improved financial table extraction

## Author

Gaurav N Ubale

Python Full Stack Developer Assignment - ARTH
