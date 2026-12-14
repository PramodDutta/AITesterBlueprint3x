"""Route one of three known statuses. No external services are called."""
from typing import TypedDict
from langgraph.graph import START, END, StateGraph


class State(TypedDict, total=False):
    status: str
    action: str


def read_result(state):
    return {"status": state["status"].lower()}


def choose(state):
    return state["status"]


def log_pass(state):
    return {"action": "Log a pass"}


def file_bug(state):
    return {"action": "Draft a bug report"}


def quarantine(state):
    return {"action": "Set aside for review"}


graph = StateGraph(State)
graph.add_node("read", read_result)
graph.add_node("log_pass", log_pass)
graph.add_node("file_bug", file_bug)
graph.add_node("quarantine", quarantine)
graph.add_edge(START, "read")

routes = {"passed": "log_pass", "failed": "file_bug", "flaky": "quarantine"}
graph.add_conditional_edges("read", choose, routes)
for destination in routes.values():
    graph.add_edge(destination, END)

app = graph.compile()
for status in ("passed", "failed", "flaky"):
    result = app.invoke({"status": status})
    print(status, "->", result["action"])
