from langchain_core.messages import AIMessage, HumanMessage

from echoes.graph.state import EchoesState


def response_formatter(state: EchoesState):
    user_message = state.user_message
    persona_response = state.persona_response
    educator_response = state.educator_response

    final_message = persona_response
    if educator_response:
        final_message += educator_response

    return {
        "final_response": final_message,
        "conversation_history": [
            HumanMessage(content=user_message),
            AIMessage(content=final_message),
        ],
    }
