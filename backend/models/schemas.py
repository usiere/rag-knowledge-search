from pydantic import BaseModel
from typing import Optional


class SearchRequest(BaseModel):
    query: str
    top_k: int = 5
    filter_metadata: Optional[dict] = None


class SourceDocument(BaseModel):
    title: str
    chunk: str
    score: float
    metadata: dict = {}


class SearchResponse(BaseModel):
    answer: str
    sources: list[SourceDocument]
    query: str
    retrieval_time_ms: float


class IngestRequest(BaseModel):
    documents: list[dict]


class IngestResponse(BaseModel):
    ingested_count: int
    total_chunks: int
    message: str


class DocumentInfo(BaseModel):
    id: str
    title: str
    metadata: dict = {}


class HealthResponse(BaseModel):
    status: str
    document_count: int
    collection_name: str
