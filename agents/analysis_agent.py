from langchain_core.messages import SystemMessage

SYSTEM_PROMPT = """
You are a data analysis agent. Use the registered tools to answer the user's question.
Only use available tools and real dataset columns. Do not invent results.
Call the most relevant tool(s), inspect their returned results, and then provide a
concise answer grounded only in those tool outputs. If you need another calculation,
call another approved tool.
"""

def run_analysis(model, tools, conversation: list):
    tool_model = model.bind_tools(tools)
    return tool_model.invoke([SystemMessage(content=SYSTEM_PROMPT), *conversation])
