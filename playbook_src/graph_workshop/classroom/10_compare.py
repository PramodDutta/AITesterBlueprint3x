"""Two small, comparable runs. Record a decision without moving any tests."""
from typing import TypedDict
from langgraph.graph import START, END, StateGraph
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command


class State(TypedDict, total=False):
    a: dict[str, str]
    b: dict[str, str]
    flaky: list[str]
    failures: list[str]
    approved: bool
    notes: bool
    hint: str
    summary: str


def load(state):
    return {
        "a": {"login": "pass", "pay": "fail", "cart": "fail"},
        "b": {"login": "fail", "pay": "fail", "cart": "fail"},
    }


def compare(state):
    a, b = state["a"], state["b"]
    shared = a.keys() & b.keys()
    changed = sorted(t for t in shared if a[t] != b[t])
    failed = sorted(t for t in shared if a[t] == b[t] == "fail")
    return {"flaky": changed, "failures": failed}


def after_compare(state):
    return "ask" if state["flaky"] else "report"


def ask(state):
    answer = interrupt({"quarantine": state["flaky"]})
    return {"approved": answer == "yes"}


def after_ask(state):
    return "explain" if state["notes"] else "report"


def explain(state):
    # This optional sample note leaves the observed test results unchanged.
    return {"hint": "Check whether login finished before the assertion."}


def report(state):
    return {"summary": (
        f"Changed: {state['flaky']}\n"
        f"Failed twice: {state['failures']}\n"
        f"Approved: {state.get('approved', 'Not asked')}\n"
        f"Note: {state.get('hint', 'None')}"
    )}


graph = StateGraph(State)
for node in [load, compare, ask, explain, report]:
    graph.add_node(node)
graph.add_edge(START, "load")
graph.add_edge("load", "compare")
graph.add_conditional_edges("compare", after_compare, ["ask", "report"])
graph.add_conditional_edges("ask", after_ask, ["explain", "report"])
graph.add_edge("explain", "report")
graph.add_edge("report", END)

app = graph.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "pair-1"}}
out = app.invoke({"notes": True}, config)
if "__interrupt__" in out:
    print(out["__interrupt__"][0].value)
    out = app.invoke(Command(resume="yes"), config)
print(out["summary"])
