from langchain_core.messages import SystemMessage, HumanMessage

def suggest_correction(model, question: str, metadata: dict, error: str) -> str:
    response = model.invoke([
        SystemMessage(content=(
            "You are a debugging assistant for a data analysis workflow. "
            "Identify the likely cause and suggest a safe correction. "
            "Do not invent columns or claim that you executed code."
        )),
        HumanMessage(content=f"Question: {question}\nMetadata: {metadata}\nError: {error}")
    ])
    return str(response.content)
