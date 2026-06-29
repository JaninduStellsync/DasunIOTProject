from pydantic import BaseModel

class Detection(BaseModel):
    class_name: str
    confidence: float