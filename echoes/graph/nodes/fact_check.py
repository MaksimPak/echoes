import string

from langchain_core.messages import HumanMessage, SystemMessage

from echoes.graph.state import EchoesState
from echoes.llm.client import llm
from echoes.prompts import load_prompt

translator = str.maketrans("", "", string.punctuation)


def fact_check(state: EchoesState):
    prompt_template = load_prompt("fact_check")
    retrieved_docs = "".join(state.retrieved_docs) if state.retrieved_docs else ""
    persona_response = state.persona_response

    system_prompt = prompt_template["system"]
    user_prompt = prompt_template["user"]

    system_msg = SystemMessage(system_prompt)
    user_msg = HumanMessage(
        user_prompt.format(
            retrieved_docs=retrieved_docs, persona_response=persona_response
        )
    )

    llm_resp = llm.invoke([system_msg, user_msg])
    parsed = llm_resp.content.strip().translate(translator).lower()

    return {"fact_check_result": parsed}
