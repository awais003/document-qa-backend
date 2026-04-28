

from app.adapters.huggingface_adapter import HuggingfaceAdapter
from app.adapters.pinecone_adapter import PineconeAdapter
import pytest

def test_full_vector_cycle():
    # 1. Initialize Adapters
    vector_db = PineconeAdapter()
    embedder = HuggingfaceAdapter()
    
    # 2. Create actual 768-dim vector from text
    test_text = "Awais Jamil is building ApexStore AI."
    vector = embedder.embed_query(test_text)
    
    # 3. Upsert to Pinecone
    test_id = "test-123"
    metadata = {"text": test_text, "source": "unit-test"}
    vector_db.upsert([test_id], [vector], [metadata])
    
    # 4. Search and Verify
    results = vector_db.search(vector, top_k=1)
    
    assert len(results) > 0
    assert results[0]['id'] == test_id
    assert results[0]['metadata']['text'] == test_text