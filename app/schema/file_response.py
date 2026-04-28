from pydantic import BaseModel
from typing import List

class Source(BaseModel):
    file_name: str
    file_path: str
    confidence_score: float
    status: str
    reason: str

class AnswerResponse(BaseModel):
    answer: str
    sources: List[Source]