"""A simulated browser test. No browser installation required."""
from typing import TypedDict
from langgraph.graph import START, END, StateGraph


class State(TypedDict, total=False):
    test: str
    browser: str
    status: str
    cleaned_up: bool


def setup(state):
    return {"browser": "chromium"}


def execute(state):
    return {"status": "passed"}


def teardown(state):
    return {"cleaned_up": True}


graph = StateGraph(State)
graph.add_node("setup", setup)
graph.add_node("execute", execute)
graph.add_node("teardown", teardown)
graph.add_edge(START, "setup")
graph.add_edge("setup", "execute")
graph.add_edge("execute", "teardown")
graph.add_edge("teardown", END)
app = graph.compile()

# Stream only the changes made by each node.
for update in app.stream({"test": "login"}, stream_mode="updates"):
    print(update)
