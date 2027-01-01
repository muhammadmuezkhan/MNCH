"""
Main entry point for the MNCH AI Assistant backend.

FastAPI application that:
1. Serves the API at http://127.0.0.1:8000
2. Provides /api/chat endpoint for frontend communication
3. Integrates LangGraph workflow via ResponseAgent
"""
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pathlib import Path

from config.settings import settings
from app.api.routes import router

# Path to the frontend index.html (project root / frontend / index.html)
FRONTEND_INDEX = Path(__file__).resolve().parents[2] / "frontend" / "index.html"

# Initialize FastAPI app
app = FastAPI(
    title="MNCH AI Assistant API",
    description="""
    MNCH (Maternal, Newborn and Child Health) AI Assistant backend.
    
    ⚠️ IMPORTANT SAFETY NOTICE:
    - This AI assistant does NOT provide confirmed medical diagnoses
    - It does NOT replace a qualified doctor, midwife, or healthcare professional
    - It does NOT prescribe medication or recommend changing prescribed medication
    - Potential emergency signs trigger immediate escalation guidance
    - Clinical rules are placeholder and must be clinician-approved before use
    """,
    version="0.1.0",
)

# Configure CORS - allow the frontend to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router, prefix="/api", tags=["chat"])


# Serve the frontend at the root URL
@app.get("/", response_class=FileResponse)
async def serve_frontend():
    return FileResponse(FRONTEND_INDEX)


def main():
    """Run the FastAPI server with uvicorn."""
    uvicorn.run(
        "app.main:app",
        host=settings.backend_host,
        port=settings.backend_port,
        reload=True,
    )


if __name__ == "__main__":
    main()
