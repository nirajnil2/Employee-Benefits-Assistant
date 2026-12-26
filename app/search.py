"""Semantic search over the text files in data/."""
from pathlib import Path

import numpy as np
from google.genai import types

DATA = Path(__file__).resolve().parent.parent / "data"


def load_chunks():
    chunks = []
    for path in sorted(DATA.glob("*.txt")):
        for part in path.read_text(encoding="utf-8").split("\n\n"):
            if part.strip():
                chunks.append({"source": path.name, "text": part.strip()})
    return chunks


def embed(client, texts, task):
    vectors = []
    for i in range(0, len(texts), 50):
        result = client.models.embed_content(
            model="gemini-embedding-001",
            contents=texts[i:i + 50],
            config=types.EmbedContentConfig(task_type=task),
        )
        vectors += [e.values for e in result.embeddings]
    matrix = np.array(vectors)
    return matrix / np.linalg.norm(matrix, axis=1, keepdims=True)


class Index:
    def __init__(self, client):
        self.client = client
        self.chunks = load_chunks()
        if not self.chunks:
            raise RuntimeError("Add at least one .txt file to the data folder.")
        self.matrix = embed(client, [c["text"] for c in self.chunks], "RETRIEVAL_DOCUMENT")

    def search(self, question, k=3):
        query = embed(self.client, [question], "RETRIEVAL_QUERY")[0]
        best = np.argsort(self.matrix @ query)[::-1][:k]
        return [self.chunks[i] for i in best]
