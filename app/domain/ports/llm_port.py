

from app.schema.file_response import AnswerResponse
from typing import Dict
from typing import List
from abc import abstractmethod
from abc import ABC

class LLMPort(ABC):

    @abstractmethod
    def generate(self, system_prompt: str, user_message: str, history: List[Dict[str, str]]) -> AnswerResponse:
        pass
    
    