# Document QA - High-Precision Industrial RAG

A professional **Document Auditing & QA** platform that provides grounded answers strictly based on uploaded documentation. Built with **FastAPI**, this system ensures high-trust responses by using a specialized "Retrieve & Re-rank" pipeline, preventing AI hallucinations.

## 🚀 Key Features

* **Grounded Question Answering:** The system is engineered to answer questions **only** from the provided documents, ensuring data integrity for auditing.
* **Two-Stage Retrieval (Industrial Standard):** 1. **Initial Search:** Pinecone vector retrieval using local `sentence-transformers`.
    2. **Refinement:** Cross-encoder re-ranking to prioritize the most relevant document chunks.
* **Ultra-Fast Generation:** Powered by **Groq (LPU™)** and **LangChain** for near-instant response times.
* **Local Embeddings:** Uses local transformer models to generate embeddings, ensuring document content stays secure during the indexing phase.
* **Stateful Chat:** Remembers context for multi-turn document exploration while maintaining high performance.

## 🛠️ Tech Stack

* **Backend:** FastAPI
* **Orchestration:** LangChain
* **Vector Store:** Pinecone
* **Embeddings:** Sentence Transformers (HuggingFace)
* **Inference:** Groq (Llama 3 / Mixtral)
* **Deployment:** Docker & Docker Compose

## 📦 Installation

1. **Clone & Setup:**
   ```bash
   git clone [https://github.com/yourusername/document-qa-backend.git](https://github.com/yourusername/document-qa-backend.git)
   cd document-qa-backend