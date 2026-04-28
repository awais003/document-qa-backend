

from app.adapters.sentence_transformers_adapter import SentenceTransformersAdapter
from app.adapters.local_storage_adapter import LocalStorageAdapter
from app.core.exceptions import AppError
from app.adapters.pinecone_adapter import PineconeAdapter
from app.adapters.huggingface_adapter import HuggingfaceAdapter
from app.core.chunking_service import ChunkingService
from app.adapters.pdf_parser_adapter import PDFParserAdapter
from app.usecase.ingest_document_usecase import IngestDocumentUsecase
from fastapi import UploadFile
from fastapi import File
from fastapi import BackgroundTasks
from fastapi import APIRouter
import os
from app.usecase.get_files_usecase import GetFilesUsecase

router = APIRouter()

# ingest document usecase
ingest_usecase = IngestDocumentUsecase(
    storage=LocalStorageAdapter(),
    document_parser=PDFParserAdapter(),
    chunker=ChunkingService(),
    embedder=SentenceTransformersAdapter(),
    vector_storage=PineconeAdapter(),
)

files_usecase = GetFilesUsecase(
    storage=LocalStorageAdapter(),
)

@router.post("/upload")
def upload_documents(files: list[UploadFile] = File(...)):

    try:
        # execute usecase
        for file in files:
            ingest_usecase.execute(file_content=file.file.read(), filename=file.filename)

        return {"status": "success"}
    except AppError as e:
        return e.to_dict()
    except Exception as e:
        return {"message": f"Internal Server Error: {str(e)}"}

@router.get("/files")
def get_files():

    try:
        # execute usecase
        files = files_usecase.execute()

        return {"files": files}
    except AppError as e:
        return e.to_dict()
    except Exception as e:
        return {"message": f"Internal Server Error: {str(e)}"}


    
