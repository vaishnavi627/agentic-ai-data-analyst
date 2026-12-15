from typing import Any, TypedDict, Annotated
from langgraph.graph.message import add_messages

class AgentState(TypedDict, total=False):
    dataset: Any
    dataset_metadata: dict
    user_question: str
    # add_messages preserves the conversation across analysis -> tools -> analysis.
    messages: Annotated[list, add_messages]
    plan: dict
    tool_results: list
    validation_status: str
    validation_feedback: str
    last_error: str
    retry_count: int
    max_retries: int
    debugger_feedback: str
    chart_spec: dict
    final_report: str
