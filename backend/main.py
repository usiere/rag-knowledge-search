from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from models.schemas import (
    SearchRequest,
    SearchResponse,
    IngestRequest,
    IngestResponse,
    HealthResponse,
)
from services.embeddings import embedding_service
from services.retriever import retriever_service
from services.generator import generator_service
from config import settings

app = FastAPI(
    title="RAG Knowledge Search",
    description="Semantic search with RAG-powered answers across research publications",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health", response_model=HealthResponse)
async def health_check():
    """Check API health and document count."""
    return HealthResponse(
        status="healthy",
        document_count=embedding_service.get_document_count(),
        collection_name=settings.COLLECTION_NAME,
    )


@app.post("/api/search", response_model=SearchResponse)
async def search(request: SearchRequest):
    """Search documents and generate a RAG-powered answer."""
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    # Retrieve relevant documents
    sources, retrieval_time_ms = retriever_service.retrieve(
        query=request.query, top_k=request.top_k
    )

    # Generate answer from retrieved context
    answer = generator_service.generate_answer(
        query=request.query, sources=sources
    )

    return SearchResponse(
        answer=answer,
        sources=sources,
        query=request.query,
        retrieval_time_ms=retrieval_time_ms,
    )


@app.post("/api/ingest", response_model=IngestResponse)
async def ingest_documents(request: IngestRequest):
    """Ingest documents into the vector store."""
    if not request.documents:
        raise HTTPException(status_code=400, detail="No documents provided")

    total_chunks = embedding_service.ingest_documents(request.documents)

    return IngestResponse(
        ingested_count=len(request.documents),
        total_chunks=total_chunks,
        message=f"Successfully ingested {len(request.documents)} documents into {total_chunks} chunks",
    )


@app.get("/api/documents")
async def list_documents():
    """List all unique documents in the vector store."""
    documents = embedding_service.get_all_documents()
    return {"documents": documents, "total": len(documents)}
