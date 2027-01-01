"""
Settings module.

Loads environment variables from the .env file and provides application-wide
configuration. All secrets (API keys, etc.) must come from environment
variables — never hardcoded in source code.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load variables from backend/.env into the environment
load_dotenv(dotenv_path=Path(__file__).resolve().parents[2] / ".env")


class Settings:
    """Application settings loaded from environment variables."""

    def __init__(self):
        # LLM provider (Google Gemini)
        self.llm_provider = os.getenv("LLM_PROVIDER", "gemini")
        self.gemini_api_key = os.getenv("GEMINI_API_KEY", "")
        self.gemini_model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

        # Embedding model (used by RAG)
        self.embedding_model = os.getenv(
            "EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2"
        )

        # ChromaDB
        self.chroma_persist_directory = os.getenv(
            "CHROMA_PERSIST_DIRECTORY", "./chroma_db"
        )

        # Backend server
        self.backend_host = os.getenv("BACKEND_HOST", "127.0.0.1")
        self.backend_port = int(os.getenv("BACKEND_PORT", "8000"))

    def validate(self):
        """
        Basic validation of required settings.
        Returns a list of warning messages (empty if all required values present).
        """
        warnings = []
        if not self.gemini_api_key or self.gemini_api_key == "your_gemini_api_key_here":
            warnings.append(
                "Warning: GEMINI_API_KEY is not set. LLM features will not work "
                "until you add a valid key to backend/.env"
            )
        return warnings


# Single settings instance used across the app
settings = Settings()
