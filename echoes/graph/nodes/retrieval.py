from typing import cast

from qdrant_client import models
from qdrant_client.http.models import FieldCondition, MatchValue

from echoes.graph.state import EchoesState
from echoes.rag.store import vector_store


def retrieval(state: EchoesState):
    user_message = state.user_message
    persona_id = state.persona_id
    chunks = vector_store.similarity_search(
        query=user_message,
        k=5,
        filter=models.Filter(
            must=FieldCondition(
                key="metadata.persona_id", match=MatchValue(value=cast(str, persona_id))
            ),
        ),
    )

    return {"retrieved_docs": [chunk.page_content for chunk in chunks]}
