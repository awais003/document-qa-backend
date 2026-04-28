from typing import List
import os
from dotenv import load_dotenv
from app.domain.ports.embedding_port import EmbeddingPort
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()

class HuggingfaceAdapter(EmbeddingPort):
    def __init__(self):
        self.model_name = os.getenv("EMBEDDING_MODEL_NAME")
        self.client = HuggingFaceEmbeddings(
            model_name=self.model_name,
            model_kwargs={
                "device": "cpu"
            },
            encode_kwargs={
                "normalize_embeddings": True
            }
        )

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        return self.client.embed_documents(texts)

    def embed_query(self, text: str) -> List[float]:
        return self.client.embed_query(text)