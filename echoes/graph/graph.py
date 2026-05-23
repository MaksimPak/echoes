from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph

from echoes.graph.edges import (
    fact_check_conditional_edge,
    persona_conditional_edge,
    router_conditional_edge,
)
from echoes.graph.nodes.educator import educator
from echoes.graph.nodes.fact_check import fact_check
from echoes.graph.nodes.persona import persona
from echoes.graph.nodes.response_formatter import response_formatter
from echoes.graph.nodes.retrieval import retrieval
from echoes.graph.nodes.router import router
from echoes.graph.state import EchoesState

graph_builder = StateGraph(EchoesState)

graph_builder.add_node("educator", educator)
graph_builder.add_node("fact_check", fact_check)
graph_builder.add_node("persona", persona)
graph_builder.add_node("response_formatter", response_formatter)
graph_builder.add_node("retrieval", retrieval)
graph_builder.add_node("router", router)

graph_builder.add_edge(START, "router")
graph_builder.add_conditional_edges(
    "router", router_conditional_edge, ["retrieval", "persona"]
)
graph_builder.add_edge("retrieval", "persona")
graph_builder.add_conditional_edges(
    "persona", persona_conditional_edge, ["fact_check", "response_formatter"]
)
graph_builder.add_conditional_edges(
    "fact_check", fact_check_conditional_edge, ["response_formatter", "educator"]
)
graph_builder.add_edge("educator", "response_formatter")
graph_builder.add_edge("response_formatter", END)


graph = graph_builder.compile(checkpointer=MemorySaver())
