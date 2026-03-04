# RAG Knowledge Search

![RAG Knowledge Search Demo](docs/screenshot.png)

A production-style Retrieval-Augmented Generation (RAG) system that enables semantic search across research publications. Built with FastAPI, LangChain, ChromaDB, and React.

Ask natural language questions and get AI-generated answers grounded in actual documents — with source citations.

## Architecture

```
┌─────────────────┐     ┌──────────────────────────────────────────────┐
│                  │     │              FastAPI Backend                 │
│   React Frontend │────▶│                                              │
│                  │     │  ┌─────────┐  ┌───────────┐  ┌───────────┐  │
│  - Search box    │◀────│  │ /ingest │  │  /search  │  │  /health  │  │
│  - Results +     │     │  └────┬────┘  └─────┬─────┘  └───────────┘  │
│    citations     │     │       │              │                       │
│  - Source docs   │     │       ▼              ▼                       │
│                  │     │  ┌─────────────────────────┐                │
│                  │     │  │     LangChain Pipeline    │                │
│                  │     │  │                           │                │
│                  │     │  │  Embeddings ──▶ Retriever │                │
│                  │     │  │       │            │      │                │
│                  │     │  │       ▼            ▼      │                │
│                  │     │  │   ChromaDB    LLM (GPT)   │                │
│                  │     │  └─────────────────────────┘                │
└─────────────────┘     └──────────────────────────────────────────────┘
```

## Tech Stack

**Backend:** Python, FastAPI, LangChain, ChromaDB, OpenAI API

**Frontend:** React, TypeScript, Tailwind CSS

**Infrastructure:** Docker, Docker Compose

## Features

- **Document ingestion** — Load and chunk documents with configurable strategies
- **Semantic search** — Vector similarity search across document embeddings
- **RAG answers** — LLM-generated answers grounded in retrieved context
- **Source citations** — Every answer includes references to source documents
- **Hybrid retrieval** — Combines semantic search with keyword filtering
- **REST API** — Clean, documented API endpoints

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- OpenAI API key

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Set your OpenAI API key
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY

# Ingest sample documents
python ingest.py

# Start the API server
uvicorn main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173 and start searching.

### Docker (alternative)

```bash
docker-compose up --build
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/ingest` | Ingest documents into the vector store |
| POST | `/api/search` | Semantic search with RAG-generated answer |
| GET | `/api/documents` | List all ingested documents |
| GET | `/api/health` | Health check |

### Example Search Request

```bash
curl -X POST http://localhost:8000/api/search \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the effects of urbanization on maternal health?", "top_k": 5}'
```

### Example Response

```json
{
  "answer": "Research indicates that urbanization has mixed effects on maternal health...",
  "sources": [
    {
      "title": "Urban Health in Developing Countries",
      "chunk": "Studies conducted across Sub-Saharan Africa show...",
      "score": 0.89
    }
  ],
  "query": "What are the effects of urbanization on maternal health?",
  "retrieval_time_ms": 142
}
```

## Project Structure

```
rag-knowledge-search/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── ingest.py            # Document ingestion pipeline
│   ├── config.py            # Configuration and environment
│   ├── services/
│   │   ├── embeddings.py    # Embedding service
│   │   ├── retriever.py     # Document retrieval logic
│   │   └── generator.py     # LLM answer generation
│   ├── models/
│   │   └── schemas.py       # Pydantic models
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── components/
│   │   │   ├── SearchBar.tsx
│   │   │   ├── ResultCard.tsx
│   │   │   └── SourceList.tsx
│   │   └── api/
│   │       └── search.ts
│   ├── package.json
│   └── index.html
├── data/
│   └── sample_documents.json
├── docker-compose.yml
├── Dockerfile
└── README.md
```

## Design Decisions

**Why ChromaDB over Pinecone/Weaviate?**
ChromaDB runs locally with zero infrastructure, making this demo self-contained. In production (like the system I built at APHRC), I'd use a managed vector store for persistence and scaling.

**Why chunk-based retrieval?**
Documents are split into overlapping chunks (512 tokens, 50 token overlap) to balance context preservation with retrieval precision. This mirrors the approach I used in production RAG systems serving 1,000+ researchers.

**Why hybrid retrieval?**
Pure semantic search misses exact keyword matches. Combining vector similarity with keyword filtering improves recall for domain-specific queries — a lesson learned from building search across 10,000+ research publications.

## License

MIT
