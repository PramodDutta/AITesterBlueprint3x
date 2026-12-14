from typing import TypedDict
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import START, END, StateGraph
from langgraph.types import Command, interrupt


class State(TypedDict, total=False):
    tests: list[str]
    approved: bool
    action: str


def detect(state):
    return {"tests": ["login", "search"]}


def ask(state):
    names = ", ".join(state["tests"])
    answer = interrupt(f"Quarantine {names}?")
    return {"approved": answer == "yes"}


def choose(state):
    return "quarantine" if state["approved"] else "skip"


def quarantine(state):
    return {"action": "Set aside for review"}


def skip(state):
    return {"action": "Keep in the suite"}


graph = StateGraph(State)
graph.add_node("detect", detect)
graph.add_node("ask", ask)
graph.add_node("quarantine", quarantine)
graph.add_node("skip", skip)
graph.add_edge(START, "detect")
graph.add_edge("detect", "ask")
graph.add_conditional_edges("ask", choose, ["quarantine", "skip"])
graph.add_edge("quarantine", END)
graph.add_edge("skip", END)

app = graph.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "review-1"}}
paused = app.invoke({}, config)
print(paused["__interrupt__"][0].value)

# A prepared reply for class. Try "no" or input().strip().lower().
answer = "yes"
final = app.invoke(Command(resume=answer), config)
print(final["action"])
