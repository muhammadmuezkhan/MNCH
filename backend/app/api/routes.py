"""
API route definitions.

Defines the HTTP endpoints the frontend calls. Each endpoint delegates work to
the LangGraph workflow via the ResponseAgent.
"""
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class ChatRequest(BaseModel):
    """Request body for the chat endpoint."""

    message: str
    session_id: str = "default"
    # Carry forward the previous follow-up state so the workflow can
    # detect whether we're responding to an already-asked question.
    previous_follow_up_question: str = ""
    previous_requires_follow_up: bool = False


class ChatResponse(BaseModel):
    """Response body for the chat endpoint."""

    response: str
    session_id: str
    requires_follow_up: bool = False
    follow_up_question: str = ""


@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Receive a message from the frontend and return a response.

    Uses the ResponseAgent to run the LangGraph workflow and generate a
    response based on the current state of the system.

    The previous follow-up question and flag are carried forward so the
    workflow knows if the user is responding to an already-asked question.
    """
    from app.agents.response_agent import ResponseAgent

    agent = ResponseAgent()
    # Create a previous state from the captured values
    from app.graph.state import MNCHState
    previous_state = MNCHState(
        follow_up_question=request.previous_follow_up_question,
        requires_follow_up=request.previous_requires_follow_up,
    )
    result = await agent.run(request.message, request.session_id, previous_state=previous_state)

    return ChatResponse(
        response=result["response"],
        session_id=result["session_id"],
        requires_follow_up=result["requires_follow_up"],
        follow_up_question=result["follow_up_question"],
    )
