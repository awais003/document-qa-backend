from typing import Dict, Any

class AppError(Exception):
    """Base exception class for the application."""
    
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message
        
    def to_dict(self) -> Dict[str, Any]:
        return {"message": self.message}