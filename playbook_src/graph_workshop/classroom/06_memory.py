import operator
from typing import Annotated, TypedDict
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import START, END, StateGraph


class State(TypedDict):
    runs: Annotated[list[str], operator.add]


def record(state):
    number = len(state["runs"]) + 1
    return {"runs": [f"run #{number}"]}


graph = StateGraph(State)
graph.add_node("record", record)
graph.add_edge(START, "record")
graph.add_edge("record", END)
app = graph.compile(checkpointer=InMemorySaver())

nightly = {"configurable": {"thread_id": "nightly"}}
smoke = {"configurable": {"thread_id": "smoke"}}

for _ in range(3):
    app.invoke({"runs": []}, nightly)
app.invoke({"runs": []}, smoke)

print("nightly", app.get_state(nightly).values["runs"])
print("smoke", app.get_state(smoke).values["runs"])
