from fastapi import FastAPI
from app.api.document_api import router as document_router
from app.api.search_api import router as search_router
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
import logging
from pathlib import Path
from fastapi.staticfiles import StaticFiles
import os

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

app = FastAPI(title="Document Ingestion")

# Direct absolute path based on your terminal output
ABSOLUTE_STORAGE_PATH = "/root/projects/document_qa/storage/documents"

# Double-check existence in the console
if os.path.exists(ABSOLUTE_STORAGE_PATH):
    print(f"✅ Success: Path found at {ABSOLUTE_STORAGE_PATH}")
    # Mount it
    app.mount("/storage/documents", StaticFiles(directory=ABSOLUTE_STORAGE_PATH), name="documents")
else:
    print(f"❌ Error: Path NOT found at {ABSOLUTE_STORAGE_PATH}")

origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Use ["*"] for testing to bypass ALL blocks
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# register routes
app.include_router(document_router, prefix="/api/v1")
app.include_router(search_router, prefix="/api/v1")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)