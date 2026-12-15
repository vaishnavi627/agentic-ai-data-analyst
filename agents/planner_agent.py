import json
from langchain_core.messages import SystemMessage, HumanMessage

SYSTEM_PROMPT = """
You are a data analysis planner. Inspect the dataset metadata and user question.
Return a JSON object with:
- objective: concise objective
- steps: list of short analysis steps
- suggested_tools: list chosen only from:
  get_column_info, get_missing_values, group_by_count, group_by_mean,
  calculate_correlation, calculate_attrition_rate
- chart: one of bar, scatter, histogram, none
Never invent column names. Use only columns in the supplied metadata.
Return JSON only.
"""

def create_plan(model, metadata: dict, question: str) -> dict:
    response = model.invoke([
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=f"Dataset metadata:\n{json.dumps(metadata, default=str)}\nQuestion: {question}")
    ])
    content = response.content
    if isinstance(content, list):
        content = "".join(part.get("text", "") for part in content if isinstance(part, dict))
    text = str(content).strip().replace("```json", "").replace("```", "").strip()
    try:
        plan = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Planner did not return valid JSON: {text}") from exc
    if not isinstance(plan.get("steps"), list):
        raise ValueError("Planner response must contain a steps list.")
    return plan
