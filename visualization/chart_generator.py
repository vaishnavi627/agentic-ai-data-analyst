import plotly.express as px

def make_chart(results: list, chart_spec: dict):
    if not results:
        return None
    chart_type = chart_spec.get("chart", "none")
    # Find the first result that is a simple category-to-number mapping.
    mapping = next((r for r in results if isinstance(r, dict) and r and all(
        isinstance(v, (int, float)) for v in r.values()
    )), None)
    if mapping is None:
        return None
    import pandas as pd
    frame = pd.DataFrame({"category": list(mapping.keys()), "value": list(mapping.values())})
    title = chart_spec.get("title", "Analysis result")
    if chart_type == "bar":
        return px.bar(frame, x="category", y="value", title=title)
    if chart_type == "scatter":
        return px.scatter(frame, x="category", y="value", title=title)
    if chart_type == "histogram":
        return px.histogram(frame, x="value", title=title)
    return None
