from langchain_core.messages import SystemMessage, HumanMessage

def create_report(model, question: str, results: list, validation_feedback: str = "") -> str:
    response = model.invoke([
        SystemMessage(content=(
            "Write a concise data analysis report with Objective, Findings, "
            "Interpretation and Limitations. Use only supplied computed results. "
            "If results are insufficient, say so. Never fabricate numbers."
        )),
        HumanMessage(content=(
            f"Question: {question}\nComputed results: {results}\n"
            f"Validation notes: {validation_feedback}"
        ))
    ])
    return str(response.content)
