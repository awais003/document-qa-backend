
from abc import abstractmethod
from typing import List
from abc import ABC

class RerankPort(ABC):

    @abstractmethod
    def rerank(self, query: str, search_results: List) -> List:
        pass