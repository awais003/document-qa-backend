

from typing import List
from app.domain.ports.storage_port import StoragePort
class GetFilesUsecase:

    def __init__(self, storage: StoragePort):
        self.storage = storage

    def execute(self) -> List[dict]:
        return self.storage.get_files()