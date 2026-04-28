

from app.core.exceptions import AppError
class Message:

    def __init__(self, role: str, content: str):
        if not role in ["user", "ai"]:
            raise AppError("role must be user or ai")
        
        self._role = role
        self._content = content

    @property
    def role(self) -> str:
        return self._role

    @property
    def content(self) -> str:
        return self._content