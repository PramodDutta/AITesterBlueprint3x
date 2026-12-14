"""A miniature project. The ticket, planning and test run are local examples."""
from html import escape
from pathlib import Path
from typing import TypedDict
from langgraph.graph import START, END, StateGraph


class State(TypedDict, total=False):
    key: str
    ticket: dict
    expected: int
    case: str
    reviews: int
    feedback: str
    failed: bool
    reason: str
    report: str


def fetch(state):
    ticket = {"summary": "Add one item to the cart", "expected_count": 1}
    return {"ticket": ticket, "reviews": 0}


def analyse(state):
    return {"expected": state["ticket"]["expected_count"]}


def plan(state):
    # The first draft omits the action. Revise once after feedback.
    case = f"Check count = {state['expected']}"
    if state.get("feedback"):
        case = "Add item. " + case
    return {"case": case}


def review(state):
    feedback = "" if "Add item" in state["case"] else "Add the action."
    return {"reviews": state["reviews"] + 1, "feedback": feedback}


def after_review(state):
    if state["feedback"] and state["reviews"] < 2:
        return "plan"
    return "execute"


def execute(state):
    # A simulated browser observation. Change 0 to 1 for a pass.
    observed = 0
    return {"failed": observed != state["expected"]}


def after_execute(state):
    return "triage" if state["failed"] else "write_report"


def triage(state):
    return {"reason": "Check the cart count and the test locator."}


def write_report(state):
    status = "Failed" if state["failed"] else "Passed"
    title = escape(state["key"] + " - " + status)
    body = escape(state["case"] + " " + state.get("reason", ""))
    page = f"<!doctype html><title>{title}</title><h1>{title}</h1><p>{body}</p>"
    path = Path("class-report.html")
    path.write_text(page, encoding="utf-8")
    return {"report": f"{status} - {path}"}


graph = StateGraph(State)
for node in [fetch, analyse, plan, review, execute, triage, write_report]:
    graph.add_node(node)

graph.add_edge(START, "fetch")
graph.add_edge("fetch", "analyse")
graph.add_edge("analyse", "plan")
graph.add_edge("plan", "review")
graph.add_conditional_edges("review", after_review, ["plan", "execute"])
graph.add_conditional_edges("execute", after_execute, ["triage", "write_report"])
graph.add_edge("triage", "write_report")
graph.add_edge("write_report", END)

app = graph.compile()
out = app.invoke({"key": "CART-1"}, {"recursion_limit": 20})
print("Reviews:", out["reviews"])
print(out["case"])
print(out["report"])
