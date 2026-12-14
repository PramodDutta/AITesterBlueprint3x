"""Use a sample model reply so the routing lesson works without an API key."""
from typing import Literal, TypedDict
from pydantic import BaseModel
from langgraph.graph import START, END, StateGraph


class Triage(BaseModel):
    category: Literal["product_bug", "test_bug", "environment", "flaky"]
    reason: str


class State(TypedDict, total=False):
    log: str
    triage: Triage
    action: str


def classify(state):
    # Use a fixed sample for each log to make this exercise reproducible.
    samples = {
        "Login button ID changed": ("test_bug", "The locator is outdated."),
        "Staging database offline": ("environment", "The database is down."),
        "Cart total is wrong": ("product_bug", "Check the total calculation."),
        "Passed on retry": ("flaky", "Results changed between attempts."),
    }
    category, reason = samples[state["log"]]
    return {"triage": Triage(category=category, reason=reason)}


def route(state):
    return state["triage"].category


actions = {
    "product_bug": "Review the product",
    "test_bug": "Fix the test",
    "environment": "Check the environment",
    "flaky": "Investigate retries",
}


def action_for(label):
    def act(state):
        return {"action": actions[label]}
    return act


graph = StateGraph(State)
graph.add_node("classify", classify)
graph.add_edge(START, "classify")
for label in actions:
    graph.add_node(label, action_for(label))
    graph.add_edge(label, END)
graph.add_conditional_edges("classify", route, list(actions))
app = graph.compile()

result = app.invoke({"log": "Login button ID changed"})
print(result["triage"].category, "-", result["triage"].reason)
print(result["action"])
