"""
RAG retrieval module.

Stores embeddings in ChromaDB and retrieves relevant documents for a query.
Kept separate from clinical danger-sign logic, as required by the safety
guidelines.
"""
import os
from dotenv import load_dotenv

load_dotenv()

try:
    from langchain_community.vectorstores import Chroma
except ImportError:  # pragma: no cover - handled at runtime
    Chroma = None

CHROMA_PERSIST_DIR = os.getenv("CHROMA_PERSIST_DIRECTORY", "./chroma_db")


class Retriever:
    """
    Manages the ChromaDB vector store and document retrieval.

    Methods:
        add_texts(texts): Add text chunks to the vector store.
        retrieve(query, k): Retrieve the top-k most relevant documents.
    """

    def __init__(self, embedding_model, persist_directory: str = CHROMA_PERSIST_DIR):
        if Chroma is None:
            raise ImportError(
                "langchain-community and chromadb are required for Chroma. "
                "Install them with: pip install langchain-community chromadb"
            )
        self.persist_directory = persist_directory
        self.embedding_model = embedding_model
        self.vectorstore = None

    def add_texts(self, texts: list):
        """
        Add a list of text chunks to the vector store.

        Creates (or overwrites) the ChromaDB collection and persists it to disk.
        """
        if not texts:
            print("Retriever: no texts to add.")
            return

        self.vectorstore = Chroma.from_texts(
            texts=texts,
            embedding=self.embedding_model,
            persist_directory=self.persist_directory,
        )
        self.vectorstore.persist()
        print(f"Retriever: added {len(texts)} chunk(s) to ChromaDB.")

    def retrieve(self, query: str, k: int = 3) -> list:
        """
        Retrieve the top-k most relevant documents for the query.

        Returns:
            A list of document content strings. Empty if no index exists.
        """
        if self.vectorstore is None:
            print("Retriever: no vectorstore initialized. Call add_texts first.")
            return []

        docs = self.vectorstore.similarity_search(query, k=k)
        return [doc.page_content for doc in docs]
