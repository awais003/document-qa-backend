

from typing import List
from .message import Message

class Conversation:
    def __init__(self, session_id: str, messages: List[Message] = None):
        self._session_id = session_id
        self._messages = messages or []

    @property
    def session_id(self) -> str:
        return self._session_id

    @property
    def messages(self) -> List[Message]:
        return list(self._messages)

    def add_user_message(self, content: str):
        self._append_and_trim(Message(role="user", content=content))

    def add_ai_message(self, content: str):
        self._append_and_trim(Message(role="ai", content=content))

    def _append_and_trim(self, message: Message):
        self._messages.append(message)
        # Business Rule: Keep only the last 10 messages
        if len(self._messages) > 10:
            self._messages = self._messages[-10:]

    def get_history_for_llm(self):
        """Formats history exactly how LangChain/LLMs expect it."""
        return [{"role": m.role, "content": m.content} for m in self._messages]