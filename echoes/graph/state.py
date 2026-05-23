from typing import Annotated, Literal, Optional

from langgraph.graph import add_messages
from pydantic import BaseModel


class EchoesState(BaseModel):
    user_message: Optional[str] = None
    persona_id: Optional[Literal["cleopatra", "lincoln"]] = None
    conversation_history: Annotated[list, add_messages] = []
    route_decision: Optional[Literal["historical", "general"]] = None
    retrieved_docs: Optional[list[str]] = None
    persona_response: Optional[str] = None
    fact_check_result: Optional[Literal["accurate", "needs_context"]] = None
    educator_response: Optional[str] = None
    final_response: Optional[str] = None