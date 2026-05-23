import string

from langchain_core.messages import HumanMessage, SystemMessage

from echoes.graph.state import EchoesState
from echoes.llm.client import llm
from echoes.prompts import load_prompt

translator = str.maketrans("", "", string.punctuation)


def router(state: EchoesState):
    prompt_template = load_prompt("router")
    system_prompt = prompt_template["system"]
    user_prompt = prompt_template["user"]

    system_msg = SystemMessage(system_prompt)
    user_msg = HumanMessage(
        user_prompt.format(persona_id=state.persona_id, user_message=state.user_message)
    )

    llm_resp = llm.invoke([system_msg, user_msg])
    parsed = llm_resp.content.strip().translate(translator).lower()

    return {"route_decision": parsed}
