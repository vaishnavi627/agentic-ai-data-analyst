from langchain_core.messages import SystemMessage, HumanMessage

def choose_chart(model, question: str, results: list) -> dict:
    response = model.invoke([
        SystemMessage(content=(
            "Choose a suitable chart for the supplied analysis results. "
            "Return JSON only: {\"chart\": \"bar|scatter|histogram|none\", "
            "\"title\": \"...\"}. Do not invent data."
        )),
        HumanMessage(content=f"Question: {question}\nResults: {results}")
    ])
    import json
    text = str(response.content).replace("```json", "").replace("```", "").strip()
    try:
        value = json.loads(text)
        return value if value.get("chart") in {"bar", "scatter", "histogram", "none"} else {"chart": "none"}
    except Exception:
        return {"chart": "none"}
