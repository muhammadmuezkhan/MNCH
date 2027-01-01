"""
Response agent.

A thin wrapper around the compiled LangGraph workflow. It accepts a user's
message, runs the workflow, and returns a dictionary the API can send to the
frontend.
"""
from app.graph.workflow import app as workflow_app
from app.graph.state import MNCHState


class ResponseAgent:
    """
    Executes the MNCH workflow for a given user input.

    Attributes:
        workflow: The compiled LangGraph application.
    """

    def __init__(self):
        self.workflow = workflow_app

    async def run(self, user_input: str, session_id: str = "default",
                  previous_state: MNCHState = None) -> dict:
        """
        Run the workflow for a user message.

        Args:
            user_input: The raw text from the patient.
            session_id: Identifier for the current conversation session.
            previous_state: Optional previous state to carry forward
                (e.g., follow_up_question, requires_follow_up between turns).

        Returns:
            A dict containing the response, session ID, and follow-up flags.
        """
        # Start with previous state if provided, otherwise create fresh
        if previous_state is not None:
            # Carry forward the follow-up question and flag between turns
            initial_state = MNCHState(
                user_input=user_input,
                session_id=session_id,
                follow_up_question=previous_state.follow_up_question,
                requires_follow_up=previous_state.requires_follow_up,
            )
        else:
            initial_state = MNCHState(
                user_input=user_input,
                session_id=session_id,
            )

        final_state = await self.workflow.ainvoke(initial_state)

        return {
            "response": final_state.get("final_response", ""),
            "session_id": final_state.get("session_id", session_id),
            "requires_follow_up": final_state.get("requires_follow_up", False),
            "follow_up_question": final_state.get("follow_up_question", ""),
        }
