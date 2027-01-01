"""
RAG chunking module.

Splits documents into smaller chunks suitable for embedding and retrieval.
Kept separate so the chunking strategy can be changed independently.
"""
from typing import List


def chunk_text(
    text: str, chunk_size: int = 500, chunk_overlap: int = 50
) -> List[str]:
    """
    Split a text into overlapping character-based chunks.

    Args:
        text: The document text to split.
        chunk_size: Target size of each chunk (in characters).
        chunk_overlap: Number of characters to overlap between adjacent chunks.

    Returns:
        A list of text chunks. Returns an empty list for empty input.
    """
    if not text:
        return []

    chunks: List[str] = []
    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(text[start:end])
        start = end - chunk_overlap

        # Guard against non-progress if overlap >= chunk_size
        if start <= 0:
            start = end

    return chunks
