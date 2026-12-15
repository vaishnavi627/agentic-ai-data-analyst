from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode
from langchain_core.messages import HumanMessage, ToolMessage
from graph.state import AgentState
from graph.nodes import (
    dataset_analyzer_node, planner_node, analysis_node, validator_node,
    debugger_node, visualization_node, reporting_node
)
from graph.routing import after_analysis, after_validation, after_debugger
from tools.registry import build_tools

def invoke_workflow(model, state):
    """Build and invoke a graph with tools bound to this uploaded DataFrame."""
    dataset_tools = build_tools(state["dataset"])

    def planner(s):
        return planner_node(s, model)

    def analysis(s):
        return analysis_node(s, model)

    def debugger(s):
        return debugger_node(s, model)

    def visualizer(s):
        return visualization_node(s, model)

    def reporter(s):
        return reporting_node(s, model)

    def validator(s):
        # Extract actual tool outputs from LangGraph ToolMessages.
        extracted = []
        for message in s.get("messages", []):
            if isinstance(message, ToolMessage):
                content = message.content
                try:
                    import json
                    parsed = json.loads(content) if isinstance(content, str) else content
                except Exception:
                    parsed = {"tool": message.name, "output": str(content)}
                if isinstance(parsed, dict):
                    extracted.append(parsed)
                else:
                    extracted.append({"tool": message.name, "output": parsed})
        updated = dict(s)
        updated["tool_results"] = extracted
        status, feedback = __import__(
            "validators.result_validator", fromlist=["validate_results"]
        ).validate_results(extracted, s.get("user_question", ""))
        return {
            "tool_results": extracted,
            "validation_status": status,
            "validation_feedback": feedback
        }

    builder = StateGraph(AgentState)
    builder.add_node("dataset_analyzer", dataset_analyzer_node)
    builder.add_node("planner", planner)
    builder.add_node("analysis", analysis)
    builder.add_node("tools", ToolNode(dataset_tools))
    builder.add_node("validator", validator)
    builder.add_node("debugger", debugger)
    builder.add_node("visualizer", visualizer)
    builder.add_node("reporter", reporter)

    builder.add_edge(START, "dataset_analyzer")
    builder.add_edge("dataset_analyzer", "planner")
    builder.add_edge("planner", "analysis")
    builder.add_conditional_edges(
        "analysis", after_analysis, {"tools": "tools", "validator": "validator"}
    )
    builder.add_edge("tools", "analysis")
    builder.add_conditional_edges(
        "validator", after_validation,
        {"visualizer": "visualizer", "debugger": "debugger", "reporter": "reporter"}
    )
    builder.add_conditional_edges(
        "debugger", after_debugger, {"analysis": "analysis", "reporter": "reporter"}
    )
    builder.add_edge("visualizer", "reporter")
    builder.add_edge("reporter", END)

    initial = dict(state)
    initial.setdefault("messages", [])
    initial.setdefault("tool_results", [])
    initial.setdefault("retry_count", 0)
    initial.setdefault("max_retries", 2)
    return builder.compile().invoke(initial)
