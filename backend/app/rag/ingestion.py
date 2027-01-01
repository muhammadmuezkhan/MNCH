"""
RAG ingestion module.

Loads medical documents from the raw data directory and prepares them for
chunking and embedding. Kept in a separate file so it can be modified
independently of chunking, embeddings, and retrieval.
"""
import os
from pathlib import Path
from typing import List

# Resolve to <project-root>/backend/data/raw
RAW_DATA_DIR = Path(__file__).resolve().parents[4] / "data" / "raw"


def load_documents() -> List[str]:
    """
    Load all text documents from the raw data directory.

    Reads .txt and .md files. Returns a list of document contents as strings.
    Silently skips files that cannot be read.
    """
    documents: List[str] = []

    if not RAW_DATA_DIR.exists():
        print(f"Note: raw data directory not found: {RAW_DATA_DIR}")
        return documents

    for file_path in RAW_DATA_DIR.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in [".txt", ".md"]:
            try:
                content = file_path.read_text(encoding="utf-8")
                if content.strip():
                    documents.append(content)
            except Exception as exc:
                print(f"Warning: could not read {file_path}: {exc}")

    print(f"Ingestion: loaded {len(documents)} document(s) from {RAW_DATA_DIR}")
    return documents
