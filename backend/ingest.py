"""
Ingest sample documents into the ChromaDB vector store.
Run this once before starting the API server.

Usage:
    python ingest.py
    python ingest.py --data-path ../data/sample_documents.json
"""

import json
import argparse
import sys
from pathlib import Path

from services.embeddings import embedding_service


def load_documents(data_path: str) -> list[dict]:
    """Load documents from a JSON file."""
    path = Path(data_path)
    if not path.exists():
        print(f"Error: File not found: {data_path}")
        sys.exit(1)

    with open(path, "r") as f:
        documents = json.load(f)

    print(f"Loaded {len(documents)} documents from {data_path}")
    return documents


def main():
    parser = argparse.ArgumentParser(description="Ingest documents into vector store")
    parser.add_argument(
        "--data-path",
        default="../data/sample_documents.json",
        help="Path to JSON file containing documents",
    )
    args = parser.parse_args()

    documents = load_documents(args.data_path)

    print("Ingesting documents...")
    total_chunks = embedding_service.ingest_documents(documents)

    print(f"Done! Ingested {len(documents)} documents into {total_chunks} chunks")
    print(f"Total documents in store: {embedding_service.get_document_count()}")


if __name__ == "__main__":
    main()
