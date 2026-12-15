from langchain_core.messages import HumanMessage
from agents.planner_agent import create_plan
from agents.analysis_agent import run_analysis
from agents.debugger_agent import suggest_correction
from agents.visualization_agent import choose_chart
from agents.reporting_agent import create_report
from tools.registry import build_tools
from validators.result_validator import validate_results

def dataset_analyzer_node(state):
    return {"dataset_metadata": state.get("dataset_metadata", {})}

def planner_node(state, model):
    plan = create_plan(model, state["dataset_metadata"], state["user_question"])
    return {"plan": plan, "last_error": ""}

def analysis_node(state, model):
    tools = build_tools(state["dataset"])
    conversation = list(state.get("messages", []))
    if not conversation:
        conversation = [HumanMessage(content=(
            f"Question: {state['user_question']}\\n"
            f"Dataset metadata: {state['dataset_metadata']}\\n"
            f"Execution plan: {state['plan']}"
        ))]
    elif state.get("debugger_feedback"):
        conversation.append(HumanMessage(content=(
            "The previous attempt needs correction. Use this guidance and retry: "
            + state["debugger_feedback"]
        )))
    message = run_analysis(model, tools, conversation)
    return {"messages": [message], "last_error": ""}

def validator_node(state):
    results = state.get("tool_results", [])
    status, feedback = validate_results(results, state.get("user_question", ""))
    return {"validation_status": status, "validation_feedback": feedback}

def debugger_node(state, model):
    feedback = suggest_correction(
        model, state["user_question"], state["dataset_metadata"],
        state.get("last_error") or state.get("validation_feedback", "Unknown issue")
    )
    return {
        "debugger_feedback": feedback,
        "retry_count": state.get("retry_count", 0) + 1
    }

def visualization_node(state, model):
    spec = choose_chart(model, state["user_question"], state.get("tool_results", []))
    return {"chart_spec": spec}

def reporting_node(state, model):
    report = create_report(
        model, state["user_question"], state.get("tool_results", []),
        state.get("validation_feedback", "")
    )
    return {"final_report": report}
