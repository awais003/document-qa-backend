
from huggingface_hub.hf_api import api
from typing import List, Dict, Any
from app.domain.ports.vector_storage_port import VectorStoragePort
from pinecone import Pinecone
import os
from dotenv import load_dotenv

load_dotenv()

class PineconeAdapter(VectorStoragePort):
    def __init__(self):
        self.pc = Pinecone(api_key=os.getenv('PINECONE_API_KEY'))
        self.index = self.pc.Index(os.getenv('PINECONE_INDEX_NAME'))
        

    def upsert(self, ids: List[str], vectors: List[List[float]], metadatas: List[Dict[str, Any]]) -> None:
        """bathes the vectors and metadatas for cloud upsert"""

        # convert ids, vectors, metadatas to zip
        to_upsert = list(zip(ids, vectors, metadatas))

        self.index.upsert(vectors=to_upsert)

    def search(self, query_vector: List[float], top_k: int=10, metadata: Dict[str, Any]=None)-> List[Dict[str, Any]]:
        response = self.index.query(
            vector=query_vector,
            top_k=top_k,
            include_metadata=True
        )

        return response['matches']

    def delete_by_metadata(self, metadata: Dict[str, Any]) -> None:
        self.index.delete(filter=metadata)