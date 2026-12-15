def validate_results(results: list, question: str):
    if not results:
        return "invalid", "No tool results were produced. The question may need a supported tool or clearer columns."
    for item in results:
        if not isinstance(item, dict):
            return "invalid", "A tool result was not returned as a structured object."
        if item.get("status") == "error":
            return "invalid", item.get("error", "A tool returned an error.")
    return "valid", "Tool outputs are structured and contain no reported execution errors. Review domain assumptions before relying on the findings."
