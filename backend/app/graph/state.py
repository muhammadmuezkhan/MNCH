"""
LangGraph state definition.

Defines the shared state object that flows between workflow nodes. Each node
reads from and updates this state as the conversation progresses.
"""
from typing import Optional, List, Dict, Any
from pydantic import BaseModel


class MNCHState(BaseModel):
    """
    State carried through the LangGraph workflow.

    Fields:
        user_input: The raw message from the patient.
        session_id: Identifier for the current conversation session.
        extracted_info: Structured information extracted from the message.
        subjective: Subjective information (what the patient reports).
        objective: Objective information (observations, measurements).
        assessment: Preliminary assessment/assumption (NOT a diagnosis).
        plan: Planned next steps.
        missing_info: List of information still needed from the patient.
        follow_up_question: Question to ask the patient if info is missing.
        danger_signs: List of identified danger signs (placeholder rules).
        risk_level: Current risk level (placeholder).
        retrieved_context: Documents retrieved from the knowledge base.
        final_response: The response to send back to the frontend.
        requires_follow_up: Whether the workflow is waiting for more input.
    """

    user_input: str = ""
    session_id: str = "default"
    extracted_info: Dict[str, Any] = {}
    subjective: str = ""
    objective: str = ""
    assessment: str = ""
    plan: str = ""
    missing_info: List[str] = []
    follow_up_question: str = ""
    danger_signs: List[str] = []
    risk_level: str = "unknown"
    retrieved_context: List[str] = []
    final_response: str = ""
    requires_follow_up: bool = False
