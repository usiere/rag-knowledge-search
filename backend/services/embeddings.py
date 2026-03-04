import chromadb
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from config import settings


class EmbeddingService:
    def __init__(self):
        self.embeddings = OpenAIEmbeddings(
            model=settings.EMBEDDING_MODEL,
            openai_api_key=settings.OPENAI_API_KEY,
        )
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.CHUNK_SIZE,
            chunk_overlap=settings.CHUNK_OVERLAP,
            separators=["\n\n", "\n", ". ", " ", ""],
        )
        self.vector_store = Chroma(
            collection_name=settings.COLLECTION_NAME,
            embedding_function=self.embeddings,
            persist_directory=settings.CHROMA_PERSIST_DIR,
        )

    def ingest_documents(self, documents: list[dict]) -> int:
        """Chunk and embed documents into the vector store."""
        langchain_docs = []
        for doc in documents:
            chunks = self.text_splitter.create_documents(
                texts=[doc["content"]],
                metadatas=[
                    {
                        "title": doc.get("title", "Untitled"),
                        "source": doc.get("source", "unknown"),
                        "year": doc.get("year", ""),
                        "authors": doc.get("authors", ""),
                    }
                ],
            )
            langchain_docs.extend(chunks)

        if langchain_docs:
            self.vector_store.add_documents(langchain_docs)

        return len(langchain_docs)

    def similarity_search(self, query: str, top_k: int = 5) -> list[tuple]:
        """Search for similar documents with relevance scores."""
        results = self.vector_store.similarity_search_with_relevance_scores(
            query, k=top_k
        )
        return results

    def get_document_count(self) -> int:
        """Return total number of documents in the collection."""
        collection = self.vector_store._collection
        return collection.count()

    def get_all_documents(self) -> list[dict]:
        """Return metadata for all documents."""
        collection = self.vector_store._collection
        result = collection.get(include=["metadatas"])
        seen_titles = set()
        documents = []
        for metadata in result["metadatas"]:
            title = metadata.get("title", "Untitled")
            if title not in seen_titles:
                seen_titles.add(title)
                documents.append(metadata)
        return documents


embedding_service = EmbeddingService()
