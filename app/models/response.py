from pydantic import BaseModel
from typing import Optional


class FaceMatchResponse(BaseModel):
    match: bool
    similarity: float
    confidence: float
    threshold: float
    faces_detected: dict
    processing_time: float
    error: Optional[str] = None


