import operator
from typing import Annotated, TypedDict
from langgraph.graph import START, END, StateGraph


class State(TypedDict, total=False):
    results: Annotated[list[str], operator.add]
    summary: str


def api(state):
    return {"results": ["API"]}


def ui(state):
    return {"results": ["UI"]}


def performance(state):
    return {"results": ["Performance"]}


def summarize(state):
    names = ", ".join(sorted(state["results"]))
    return {"summary": f"{len(state['results'])} suites reported: {names}"}


graph = StateGraph(State)
graph.add_node("api", api)
graph.add_node("ui", ui)
graph.add_node("performance", performance)
graph.add_node("summarize", summarize)

suites = ["api", "ui", "performance"]
for name in suites:
    graph.add_edge(START, name)
graph.add_edge(suites, "summarize")  # Wait for all three.
graph.add_edge("summarize", END)

app = graph.compile()
print(app.invoke({"results": []})["summary"])
