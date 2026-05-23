from langchain_core.messages import HumanMessage, SystemMessage

from echoes.graph.state import EchoesState
from echoes.llm.client import llm
from echoes.prompts import load_prompt


def educator(state: EchoesState):
    prompt_template = load_prompt("educator")
    usr_msg = state.user_message
    persona_response = state.persona_response
    docs = state.retrieved_docs

    system_prompt = SystemMessage(prompt_template["system"])
    user_prompt = HumanMessage(
        prompt_template["user"].format(
            user_message=usr_msg,
            persona_response=persona_response,
            retrieved_docs=docs,
        )
    )
    llm_resp = llm.invoke([system_prompt, user_prompt])

    return {"educator_response": llm_resp.content}
