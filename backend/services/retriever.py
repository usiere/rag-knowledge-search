import time
from services.embeddings import embedding_service
from models.schemas import SourceDocument


class RetrieverService:
    def __init__(self):
        self.embedding_service = embedding_service

    def retrieve(self, query: str, top_k: int = 5) -> tuple[list[SourceDocument], float]:
        """Retrieve relevant documents for a query. Returns sources and time taken."""
        start = time.time()

        results = self.embedding_service.similarity_search(query, top_k=top_k)

        sources = []
        for doc, score in results:
            sources.append(
                SourceDocument(
                    title=doc.metadata.get("title", "Untitled"),
                    chunk=doc.page_content,
                    score=round(score, 3),
                    metadata={
                        "source": doc.metadata.get("source", ""),
                        "year": doc.metadata.get("year", ""),
                        "authors": doc.metadata.get("authors", ""),
                    },
                )
            )

        elapsed_ms = round((time.time() - start) * 1000, 1)
        return sources, elapsed_ms


retriever_service = RetrieverService()
