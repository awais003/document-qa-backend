
from typing import List
from app.domain.ports.storage_port import StoragePort
import os

class LocalStorageAdapter(StoragePort):

    def __init__(self, document_path="storage/documents"):
        self.document_path = document_path
        os.makedirs(self.document_path, exist_ok=True)

    def save(self, file_content: bytes, filename: str) -> str:
        """
        Save the file content and return the path to the saved file.
        """
        filepath = os.path.join(self.document_path, filename)
        with open(filepath, "wb") as f:
            f.write(file_content)

        return filepath

    def get_files(self) -> List[dict]:
        """
        Get all the files in the storage directory and return filename and filepath.
        """
        files = []
        for filename in os.listdir(self.document_path):
            filepath = os.path.join(self.document_path, filename)
            files.append({
                "filename": filename,
                "filepath": filepath
            })
        return files