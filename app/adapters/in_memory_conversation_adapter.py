

from app.domain.ports.conversation_port import ConversationPort
from app.domain.entities.conversation import Conversation


class InMemoryConversationAdapter(ConversationPort):

    def __init__(self):
        self._storage = {}

    def find_by_id(self, session_id: str) -> Conversation:
        if session_id not in self._storage:
            return Conversation(session_id=session_id)
        
        return self._storage[session_id]

    def save(self, conversation: Conversation) -> None:
        self._storage[conversation.session_id] = conversation