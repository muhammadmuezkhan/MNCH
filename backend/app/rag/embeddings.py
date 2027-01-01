"""
RAG embeddings module.

Provides a LangChain-compatible Hugging Face embedding model. Kept separate so
the embedding model can be changed independently.
"""
import os
from dotenv import load_dotenv

load_dotenv()

try:
    from langchain_community.embeddings import HuggingFaceEmbeddings
except ImportError:  # pragma: no cover - handled at runtime
    HuggingFaceEmbeddings = None

#hello muez
class EmbeddingProvider:
    """
    Wraps a Hugging Face sentence-transformers embedding model.

    The model name can be configured through the EMBEDDING_MODEL environment
    variable (defaults to all-MiniLM-L6-v2).
    """

    def __init__(self, model_name: str = None):
        self.model_name = model_name or os.getenv(
            "EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2"
        )
        self.embeddings = None
        self._initialize()

    def _initialize(self):
        """Create the LangChain embedding model instance."""
        if HuggingFaceEmbeddings is None:
            raise ImportError(
                "langchain-community is required for HuggingFaceEmbeddings. "
                "Install it with: pip install langchain-community"
            )
        self.embeddings = HuggingFaceEmbeddings(model_name=self.model_name)

    def get_embeddings(self):
        """Return the LangChain embedding model instance."""
        return self.embeddings
