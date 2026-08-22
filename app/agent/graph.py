from langgraph.graph import END, START, StateGraph

from app.agent.nodes.agent_node import agent_node
from app.agent.state import AgentState


# Build and compile the Level-1 Bank Assist LangGraph.
def build_graph():
    builder = StateGraph(AgentState)
    builder.add_node("agent", agent_node)
    builder.add_edge(START, "agent")
    builder.add_edge("agent", END)
    return builder.compile()


graph = build_graph()