def after_analysis(state):
    messages = state.get("messages", [])
    if messages and getattr(messages[-1], "tool_calls", None):
        return "tools"
    # If the model did not request a tool, validate and report insufficiency.
    return "validator"

def after_validation(state):
    if state.get("validation_status") == "valid":
        return "visualizer"
    if state.get("retry_count", 0) < state.get("max_retries", 2):
        return "debugger"
    return "reporter"

def after_debugger(state):
    # A bounded retry returns to analysis. The debugger feedback is included
    # in the next analysis request by the workflow's analysis node.
    if state.get("retry_count", 0) <= state.get("max_retries", 2):
        return "analysis"
    return "reporter"
