from typing import TypedDict
from langgraph.graph import START, END, StateGraph


# 1. List the fields we can use. Some arrive later.
class State(TypedDict, total=False):
    tester: str
    greeting: str


# 2. Write a function that returns one update.
def greet(state):
    return {"greeting": f"Hello {state['tester']}, your first graph ran."}


# 3. Give the function a name and connect it.
graph = StateGraph(State)
graph.add_node("greet", greet)
graph.add_edge(START, "greet")
graph.add_edge("greet", END)

# 4. Prepare the graph, then run it with a name.
app = graph.compile()
result = app.invoke({"tester": "Pramod"})
print(result["tester"])
print(result["greeting"])

# To see this graph as Mermaid text, uncomment the next line.
# print(app.get_graph().draw_mermaid())
