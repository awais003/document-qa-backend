

from abc import abstractmethod, ABC

class DocumentParserPort(ABC):

    @abstractmethod
    def parse(self, file_path: str) -> str:
        pass