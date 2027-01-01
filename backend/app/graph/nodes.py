"""
LangGraph workflow nodes.

Each node is an async function that receives the current state, performs one
step of the workflow, and returns the updated state. Nodes are kept small and
focused so they are easy to understand, test, and replace.
"""
from app.graph.state import MNCHState
from app.llm import gemini
from app.safety.danger_signs import check_danger_signs


async def input_processing_node(state: MNCHState) -> MNCHState:
    """
    Receive and validate the patient's input.

    If the input is empty, ask the patient to describe their concern.
    """
    if not state.user_input or not state.user_input.strip():
        state.final_response = "Please describe your concern so I can help."
        state.requires_follow_up = True
    return state


async def information_extraction_node(state: MNCHState) -> MNCHState:
    """
    Extract relevant information from the patient's message.

    Placeholder: a later step will use an LLM to pull out structured details
    such as symptoms, duration, and patient history.
    """
    state.extracted_info = {"raw_message": state.user_input}
    return state


async def patient_context_node(state: MNCHState) -> MNCHState:
    """
    Organize information into subjective/objective/assessment/plan categories.

    Placeholder: stores the user's message as the subjective report.
    """
    state.subjective = state.user_input
    return state


async def follow_up_questions_node(state: MNCHState) -> MNCHState:
    """
    Identify missing information and prepare a follow-up question.

    SMART HANDLING:
    - If this is a NEW conversation (no previous follow-up question), always ask.
    - If the user is RESPONDING to the previous follow-up (their message
      contains symptom details, pain location, fever reading, etc.), then
      clear the flag and store the info so the workflow can proceed.
    - Otherwise, ask the follow-up question as usual.
    """
    state.missing_info = []

    user_msg = state.user_input.lower() if state.user_input else ""

    # Check if we already asked a follow-up question earlier in this session
    # (i.e., state.follow_up_question was already set from a previous run)
    already_asked = state.follow_up_question is not None and state.follow_up_question != ""

    if already_asked:
        # USER IS RESPONDING to the follow-up question we previously asked.
        # Don't re-ask; instead, extract info from their response and proceed.

        # If user provided useful symptom info, clear the follow-up flag
        # so the workflow moves to response generation.
        symptom_keywords = [
            "headache", "fever", "pain", "bleeding", "dizziness",
            "nausea", "vomiting", "swelling", "difficulty breathing",
            "chills", "fatigue", "cramping", "swelling"
        ]

        has_symptom_info = any(kw in user_msg for kw in symptom_keywords)

        if has_symptom_info:
            # User gave us info - store it and clear follow-up flag
            state.missing_info.append("user_provided_symptoms")
            state.requires_follow_up = False
            state.follow_up_question = ""  # Clear so response generation proceeds
            # Store the user's response as additional info
            state.extracted_info["user_response"] = state.user_input
            print(f"DEBUG: User responded with symptoms, proceeding without re-asking")
        else:
            # User didn't provide clear symptom info, so ask again
            state.follow_up_question = "Could you tell me more about your symptoms?"
            state.requires_follow_up = True
    else:
        # NEW conversation - ask the follow-up question
        state.follow_up_question = "Could you tell me more about your symptoms?"
        state.requires_follow_up = True

    return state


async def danger_sign_identification_node(state: MNCHState) -> MNCHState:
    """
    Check for maternal, newborn, and child health danger signs.

    Placeholder: uses keyword-based rules from app/safety/danger_signs.py.
    These rules are NOT clinically validated and must be reviewed by clinicians.
    """
    combined_text = " ".join(
        str(value)
        for value in (state.user_input, state.subjective, state.extracted_info)
    )
    state.danger_signs = check_danger_signs(combined_text)
    return state


async def risk_assessment_node(state: MNCHState) -> MNCHState:
    """
    Determine the appropriate escalation pathway using clinician-approved rules.

    Placeholder: assigns a default low risk level. Real risk logic must be
    clinician-approved before production use.
    """
    state.risk_level = "low"
    return state


async def rag_retrieval_node(state: MNCHState) -> MNCHState:
    """
    Retrieve relevant information from the medical knowledge base.

    Placeholder: no documents retrieved yet. Wired to the RAG module later.
    """
    state.retrieved_context = []
    return state


async def response_generation_node(state: MNCHState) -> MNCHState:
    """
    Generate the final response to send to the frontend.

    Priority order:
    1. If follow-up question is required → return the follow-up question
    2. If danger signs were identified → return warning with danger signs
    3. Otherwise → generate a response with Gemini
    """
    # Follow-up and emergency responses are intentionally deterministic.
    if state.requires_follow_up and state.follow_up_question:
        state.final_response = state.follow_up_question
    elif state.danger_signs:
        state.final_response = (
            f"⚠️ Potential concern(s) identified: {', '.join(state.danger_signs)}. "
            "Please seek immediate medical attention."
        )
    else:
        context_parts = []
        if state.retrieved_context:
            context_parts.append(
                "Retrieved guidance:\n"
                + "\n".join(f"- {doc}" for doc in state.retrieved_context[:3])
            )
        if state.risk_level:
            context_parts.append(f"Workflow risk level: {state.risk_level}")
        if state.extracted_info:
            context_parts.append(f"Extracted information: {state.extracted_info}")

        try:
            state.final_response = await gemini.generate(
                state.user_input,
                context="\n".join(context_parts),
            )
        except Exception as exc:
            print(f"Gemini generation failed: {exc}")
            state.final_response = (
                "I’m unable to generate a response right now. "
                "Please try again later, and seek immediate medical help "
                "if there is a serious or emergency concern."
            )
    return state
