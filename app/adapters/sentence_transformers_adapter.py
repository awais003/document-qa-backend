

from app.domain.ports.embedding_port import EmbeddingPort
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
import os

load_dotenv()

class SentenceTransformersAdapter(EmbeddingPort):

    def __init__(self):
        model_name = os.getenv("EMBEDDING_MODEL_NAME")
        self.model = SentenceTransformer(model_name)

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return self.model.encode(texts, normalize_embeddings=True).tolist()

    def embed_query(self, query: str) -> list[float]:
        return self.model.encode(query, normalize_embeddings=True).tolist()
