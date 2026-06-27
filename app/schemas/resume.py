from pydantic import BaseModel
from datetime import datetime

class ResumeResponse(BaseModel):
    id: int
    file_name: str
    file_path: str
    uploaded_at: datetime
    batch_id: int

    class Config:
        from_attributes = True
