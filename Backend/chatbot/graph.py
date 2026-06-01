from langgraph.graph import StateGraph, START, END
from .node import retrieve_node, grade_node, generate_node, AgentState
from langgraph.checkpoint.memory import MemorySaver

memory = MemorySaver()

graph = StateGraph(AgentState)
graph.add_node("retrieve", retrieve_node)
graph.add_node("grade", grade_node)
graph.add_node("generate", generate_node)

graph.add_edge(START, "retrieve")
graph.add_edge("retrieve", "grade")
graph.add_edge("grade", "generate")
graph.add_edge("generate", END)


graph.add_conditional_edges(
    "grade",
    lambda state: "generate" if state["is_relevant"] else END
)
app = graph.compile(checkpointer=memory)
