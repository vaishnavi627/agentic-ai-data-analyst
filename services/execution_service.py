from graph.workflow import invoke_workflow

def run_dataset_analysis(model, df, question: str, metadata: dict, max_retries: int = 2):
    state = {
        "dataset": df,
        "dataset_metadata": metadata,
        "user_question": question,
        "messages": [],
        "plan": {},
        "tool_results": [],
        "validation_status": "pending",
        "validation_feedback": "",
        "last_error": "",
        "retry_count": 0,
        "max_retries": max_retries,
        "debugger_feedback": "",
        "final_report": "",
        "chart_spec": {},
    }
    return invoke_workflow(model, state)
