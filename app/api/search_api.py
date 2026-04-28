

from app.adapters.sentence_transformers_adapter import SentenceTransformersAdapter
from app.adapters.groq_adapter import GroqAdapter
from langchain.chains import llm
from app.adapters.flashrank_adapter import FlashrankAdapter
from app.core.exceptions import AppError
from app.adapters.huggingface_adapter import HuggingfaceAdapter
from app.adapters.pinecone_adapter import PineconeAdapter
from app.usecase.query_document_usecase import QueryDocumentUsecase
from app.adapters.in_memory_conversation_adapter import InMemoryConversationAdapter
from fastapi import APIRouter

router = APIRouter()

usecase = QueryDocumentUsecase(
    vector_storage=PineconeAdapter(),
    embedder=SentenceTransformersAdapter(),
    reranker=FlashrankAdapter(),
    llm=GroqAdapter(),
    conversation_port=InMemoryConversationAdapter(),
)

@router.get("/search")
def search_documents(query: str, session_id: str = ""):
    try:
        result = usecase.execute(query=query, session_id=session_id, top_k=100)
        return {"query": query, "result": result}
    except AppError as e:
        return e.to_dict()
    except Exception as e:
        return {"message": f"Internal Server Error: {str(e)}"}
    