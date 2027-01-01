"""
LangGraph workflow orchestration.

Wires the individual nodes together with edges and compiles the graph.
Conditional edges will be added in later steps to handle follow-up questions
and danger-sign escalation.
"""
from langgraph.graph import StateGraph, END
from app.graph.state import MNCHState
from app.graph import nodes


def build_workflow():
    """
    Build and compile the MNCH LangGraph workflow.

    Returns:
        A compiled LangGraph that can be invoked with an initial MNCHState.
    """
    workflow = StateGraph(MNCHState)

    # Register all nodes
    workflow.add_node("input_processing", nodes.input_processing_node)
    workflow.add_node("information_extraction", nodes.information_extraction_node)
    workflow.add_node("patient_context", nodes.patient_context_node)
    workflow.add_node("follow_up_questions", nodes.follow_up_questions_node)
    workflow.add_node(
        "danger_sign_identification", nodes.danger_sign_identification_node
    )
    workflow.add_node("risk_assessment", nodes.risk_assessment_node)
    workflow.add_node("rag_retrieval", nodes.rag_retrieval_node)
    workflow.add_node("response_generation", nodes.response_generation_node)

    # Entry point
    workflow.set_entry_point("input_processing")

    # Sequential edges (conditional edges added in later steps)
    workflow.add_edge("input_processing", "information_extraction")
    workflow.add_edge("information_extraction", "patient_context")
    workflow.add_edge("patient_context", "danger_sign_identification")
    workflow.add_edge("danger_sign_identification", "risk_assessment")
    workflow.add_edge("risk_assessment", "follow_up_questions")
    workflow.add_edge("follow_up_questions", "response_generation")
    workflow.add_edge("response_generation", END)

    return workflow.compile()


# Compiled graph instance used by the response agent
app = build_workflow()
