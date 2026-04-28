from abc import ABC, abstractmethod 
from typing import List

class EmbeddingPort(ABC):
    
    @abstractmethod
    def embed_query(self, query: str) -> list[list[float]]:
        pass

    @abstractmethod
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        pass