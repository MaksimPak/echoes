from typing import Literal, Optional

from fastapi import FastAPI
from pydantic import BaseModel
from starlette.responses import StreamingResponse

from echoes.graph.graph import graph

app = FastAPI(
    title="Echoes app",
    description="Talk to historical figures using llm.",
    version="0.0.0",
)


class ChatRequest(BaseModel):
    persona_id: Literal["cleopatra", "lincoln"]
    question: str
    thread_id: Optional[str] = None


@app.post("/chat")
async def chat(req: ChatRequest):

    async def stream_response():
        async for event in graph.astream_events(
            {"persona_id": req.persona_id, "user_message": req.question},
            config={"configurable": {"thread_id": req.thread_id}},
            version="v2",
        ):
            if event["event"] == "on_chat_model_stream":
                node = event["metadata"].get("langgraph_node")
                if node in ("persona", "educator"):
                    token = event["data"]["chunk"].content
                    if token:
                        yield token

    return StreamingResponse(
        stream_response(),
        media_type="text/event-stream",
    )
