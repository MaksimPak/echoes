from echoes.graph.state import EchoesState


def router_conditional_edge(state: EchoesState):
    if state.route_decision == "historical":
        return "retrieval"

    return "persona"


def persona_conditional_edge(state: EchoesState):
    if state.retrieved_docs is not None:
        return "fact_check"

    return "response_formatter"


def fact_check_conditional_edge(state: EchoesState):
    if state.fact_check_result == "accurate":
        return "response_formatter"
    return "educator"
