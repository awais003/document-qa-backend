

from typing import Dict
from typing import Any
from typing import List
from abc import ABC


class VectorStoragePort(ABC):

    def upsert(self, ids: List[str], vectors: List[List[float]], metadatas: List[Dict[str, Any]]) -> None:
        pass

    def search(self, query_vector: List[float], top_k: int=5, metadata: Dict[str, Any]=None)-> List[Dict[str, Any]]:
        pass

    def delete_by_metadata(self, metadata: Dict[str, Any]) -> None:
        pass