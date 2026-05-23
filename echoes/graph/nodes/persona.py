from langchain_core.messages import HumanMessage, SystemMessage

from echoes.graph.state import EchoesState
from echoes.llm.client import llm
from echoes.prompts import load_prompt


def persona(state: EchoesState):
    persona_id = state.persona_id
    prompt_template = load_prompt(f"personas/{persona_id}")

    user_msg = state.user_message
    retrieved_docs = state.retrieved_docs
    context_block = "\n\n".join(retrieved_docs) if retrieved_docs else ""

    sys_message = SystemMessage(prompt_template["system"])
    usr_prompt = HumanMessage(
        prompt_template["user"].format(
            context_block=context_block, user_message=user_msg
        )
    )
    messages = [sys_message] + state.conversation_history + [usr_prompt]

    llm_resp = llm.invoke(messages)
    return {"persona_response": llm_resp.content}
