"""The overview. Change the sample result and follow the other arrow."""
from typing import TypedDict

from langgraph.graph import START, END, StateGraph


class State(TypedDict, total=False):
    test: str
    passed: bool
    action: str


def run_test(state):
    # Simulated result. Change True to False to try the other path.
    return {"passed": True}


def choose(state):
    return "log_pass" if state["passed"] else "flag_bug"


def log_pass(state):
    return {"action": "Log a pass"}


def flag_bug(state):
    return {"action": "Flag a possible bug"}


graph = StateGraph(State)
graph.add_node("run_test", run_test)
graph.add_node("log_pass", log_pass)
graph.add_node("flag_bug", flag_bug)
graph.add_edge(START, "run_test")
graph.add_conditional_edges("run_test", choose, ["log_pass", "flag_bug"])
graph.add_edge("log_pass", END)
graph.add_edge("flag_bug", END)

app = graph.compile()
print(app.invoke({"test": "login"}))
