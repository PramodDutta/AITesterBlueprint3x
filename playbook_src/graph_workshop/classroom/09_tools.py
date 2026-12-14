"""Script the model's replies, but execute a real tool and route its result."""
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.tools import tool
from langgraph.graph import START, END, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition


@tool
def history(test: str) -> str:
    """Look up recent results for one test."""
    return {"login": "pass, fail, pass", "checkout": "fail, fail, fail"}[test]


def agent(state):
    last = state["messages"][-1]
    if isinstance(last, ToolMessage):
        # Simulate how a model uses the evidence from the tool.
        mixed = "pass" in last.content and "fail" in last.content
        text = "Possible flake" if mixed else "Consistent results"
        reply = AIMessage(content=f"{last.content} -> {text}")
    else:
        # A tool request describes the function and its arguments.
        call = {"name": "history", "args": {"test": last.content}, "id": "1"}
        reply = AIMessage(content="", tool_calls=[call])
    return {"messages": [reply]}


graph = StateGraph(MessagesState)
graph.add_node("agent", agent)
graph.add_node("tools", ToolNode([history]))
graph.add_edge(START, "agent")
graph.add_conditional_edges("agent", tools_condition, ["tools", END])
graph.add_edge("tools", "agent")
app = graph.compile()

question = HumanMessage(content="login")
out = app.invoke({"messages": [question]}, {"recursion_limit": 8})
print(out["messages"][-1].content)
