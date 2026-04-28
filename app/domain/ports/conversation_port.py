

from abc import ABC, abstractmethod
from app.domain.entities.conversation import Conversation

class ConversationPort(ABC):

    @abstractmethod
    def find_by_id(self, session_id: str) -> Conversation:
        pass

    @abstractmethod
    def save(self, conversation: Conversation) -> None:
        pass

    