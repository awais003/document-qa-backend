


from typing import List
from abc import abstractmethod
from abc import ABC

class StoragePort(ABC):

    @abstractmethod
    def save(self, file_content: bytes, filename: str) -> str:
        """
        Save the file content and return the path to the saved file. 
        """
        pass

    @abstractmethod
    def get_files(self) -> List[dict]:
        """
        Get all the files in the storage directory and return filename and filepath.
        """
        pass