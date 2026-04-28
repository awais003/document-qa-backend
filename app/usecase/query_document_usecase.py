

from app.schema.file_response import AnswerResponse
from app.domain.ports.conversation_port import ConversationPort
from app.domain.ports.llm_port import LLMPort
from typing import List
from app.domain.ports.rerank_port import RerankPort
from app.domain.ports.embedding_port import EmbeddingPort
from app.domain.ports.vector_storage_port import VectorStoragePort
import logging

logger = logging.getLogger("app")

class QueryDocumentUsecase:
    def __init__(self, vector_storage: VectorStoragePort, embedder: EmbeddingPort, reranker: RerankPort, llm: LLMPort, conversation_port: ConversationPort):
        self.vector_storage = vector_storage
        self.embedder = embedder
        self.reranker = reranker
        self.llm = llm
        self.conversation_port = conversation_port


    def execute(self, query: str, top_k: int = 10, session_id: str = "") -> AnswerResponse:
        logger.info("Starting search usecase...")

        # find session id
        conversation = self.conversation_port.find_by_id(session_id)
        print(conversation.get_history_for_llm())

        # Create embeddings for the query
        query_vector = self.embedder.embed_query(query)

        # Query Pinecone
        results = self.vector_storage.search(query_vector, top_k=top_k)

        # format results
        candidates = []
        for result in results:
            candidates.append({
                "filename": result['metadata'].get('filename'),
                "content": result['metadata'].get('text'),
                "filepath": result['metadata'].get('filepath'),
                "score": result['score']
            })

        # rerank results
        ranked_results = self.reranker.rerank(query, candidates)

        logger.info("Results re-reranked")

        if not ranked_results:
            return {
                "answer": "I couldn't find any relevant information in the uploaded documents.",
                "sources": []
            }

        logger.info("Results re-reranked: %s", ranked_results)

        # generate final answer by llm
        context = ""
        for i, doc in enumerate(ranked_results):
            context += f"Document {i+1}: {doc['filename']}\nFilepath: {doc['filepath']}\nContent: {doc['content']}\n\n"
            
        logger.info("Generating final answer by llm")

        answer = self.llm.generate(system_prompt=self._get_system_prompt(context), user_prompt=query, history=conversation.get_history_for_llm())

        # clean llm answer
        cleaned_answer = self._clean_llm_answer(answer)

        logger.info("Answer generated")

        # add ai message to conversation
        conversation.add_user_message(query)
        conversation.add_ai_message(cleaned_answer.answer)
        self.conversation_port.save(conversation)

        return cleaned_answer
        """return {
            "answer": answer,
            "sources": [
                {
                    "filename": r['filename'],
                    "filepath": r['filepath'],
                    "score": round(r['score'], 2)
                }
                for r in ranked_results
            ],
            "history_count": len(conversation.get_history_for_llm())
        }"""

    def _get_system_prompt(self, context: str) -> str:
        system_prompt = f"""
### ROLE
You are the "ApexStore AI Document Auditor." Your task is to extract information from relevant documents and ignore noisy or irrelevant matches.

### EVALUATION CRITERIA
- RELEVANT: The document directly mentions the person, ID, or specific topic requested.
- IRRELEVANT: The document is about a different person or unrelated topic, even if it has a high similarity score in the search engine.

### OUTPUT FORMAT (Strict JSON)
Return ONLY a JSON object with this structure:
{{{{
  "answer": "Your detailed answer based only on relevant data.",
  "sources": [
    {{{{
      "file_name": "exact_filename.pdf",
      "file_path": "/path/to/file",
      "confidence_score": 0.95,
      "status": "relevant",
      "reason": "Direct match for Awais Jamil"
    }}}},
    {{{{
      "file_name": "other_cv.pdf",
      "file_path": "/path/to/other",
      "confidence_score": 0.10,
      "status": "ignored",
      "reason": "Contains information for Noman Ali, not requested."
    }}}}
  ]
}}}}

### CONTEXT FOR EVALUATION:
{context}
"""
        return system_prompt

    def _clean_llm_answer(self, answer: AnswerResponse) -> AnswerResponse:
        # remove unneccessary data from answer
        answer.answer = answer.answer.replace("\n", " ")
        answer.answer = answer.answer.strip()
        
        # remove sources if not relevant
        answer.sources = [source for source in answer.sources if source.status == "relevant" and source.confidence_score >=0.7]

        # remove duplicate sources
        answer.sources = list({item.file_name:item for item in answer.sources}.values())
        
        return answer