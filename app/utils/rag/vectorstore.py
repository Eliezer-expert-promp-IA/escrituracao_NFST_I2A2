from __future__ import annotations

from pathlib import Path
from typing import Iterable

import chromadb
from chromadb.config import Settings


class VectorStore:
    def __init__(self, persist_directory: Path) -> None:
        self._client = chromadb.PersistentClient(path=str(persist_directory), settings=Settings(
            anonymized_telemetry=False,
        ))

    def get_or_create(self, name: str):
        return self._client.get_or_create_collection(name)

    def add_texts(self, collection_name: str, texts: Iterable[str], metadatas: list[dict] | None = None):
        collection = self.get_or_create(collection_name)
        ids = [f"doc_{i}" for i, _ in enumerate(texts)]
        collection.add(documents=list(texts), metadatas=metadatas, ids=ids)

    def similarity_search(self, collection_name: str, query_text: str, n_results: int = 3) -> list[dict]:
        collection = self.get_or_create(collection_name)
        result = collection.query(query_texts=[query_text], n_results=n_results)
        docs = []
        for i in range(len(result.get("ids", [[]])[0])):
            docs.append({
                "id": result["ids"][0][i],
                "document": result["documents"][0][i],
                "metadata": (result.get("metadatas") or [[None]])[0][i],
            })
        return docs