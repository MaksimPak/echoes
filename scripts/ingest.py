from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from echoes.rag.store import vector_store

DATA_DIR = Path("data/documents")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100,
)


def ingest(persona_id):
    persona_dir = DATA_DIR / persona_id
    for file_path in persona_dir.glob("*.md"):
        loader = TextLoader(str(file_path))
        docs = loader.load()
        chunks = text_splitter.split_documents(docs)
        for chunk in chunks:
            chunk.metadata["persona_id"] = persona_id
            chunk.metadata["source"] = file_path.name

        vector_store.add_documents(chunks)
        print(f"Ingested {len(chunks)} chunks from {file_path.name}")


def main():
    for persona_dir in DATA_DIR.iterdir():
        if persona_dir.is_dir():
            print(f"Ingesting {persona_dir.name}")
            ingest(persona_dir.name)
    print("Done")


if __name__ == "__main__":
    main()
