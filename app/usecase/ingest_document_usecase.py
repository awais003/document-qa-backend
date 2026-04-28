

import uuid
from app.domain.ports.vector_storage_port import VectorStoragePort
from app.domain.ports.embedding_port import EmbeddingPort
from app.core.chunking_service import ChunkingService
from app.domain.ports.document_parser_port import DocumentParserPort
from app.domain.ports.storage_port import StoragePort


class IngestDocumentUsecase:

    def __init__(self, storage: StoragePort, document_parser: DocumentParserPort, chunker: ChunkingService, embedder: EmbeddingPort, vector_storage: VectorStoragePort):
        self.storage = storage
        self.document_parser = document_parser
        self.chunker = chunker
        self.embedder = embedder
        self.vector_storage = vector_storage
        
    def execute(self, file_content: bytes, filename: str) -> None:
        # store file to storage
        filepath = self.storage.save(file_content, filename)

        # parse document
        document_text = self.document_parser.parse(filepath)

        # prepare metadata
        metadata= {
            "filepath": filepath,
            "filename": filename,
            "source": "api"
        }

        # convert text into chunks
        chunks = self.chunker.split_text(
            text=document_text,
            metadata=metadata,
        )
        texts = [c['text'] for c in chunks]
        metadatas = [c['metadata'] for c in chunks]

        # create ids
        ids = [str(uuid.uuid4()) for _ in range(len(chunks))]

        # create embeddings
        vectors = self.embedder.embed_documents(
            texts=texts
        )

        # store data into pinecone
        self.vector_storage.upsert(
            ids=ids,
            vectors=vectors,
            metadatas=metadatas
        )

