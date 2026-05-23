from langchain_ollama import OllamaEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams

COLLECTION_NAME = "echoes"

embeddings = OllamaEmbeddings(model="nomic-embed-text")

client = QdrantClient(url="http://localhost:6333")

if not client.collection_exists("echoes"):
    client.create_collection(
        collection_name="echoes",
        vectors_config=VectorParams(
            size=768,  # nomic-embed-text dimensions
            distance=Distance.COSINE,
        ),
    )

vector_store = QdrantVectorStore(
    client=client,
    collection_name=COLLECTION_NAME,
    embedding=embeddings,
)