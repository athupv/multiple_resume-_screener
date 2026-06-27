from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class JobDescriptionBase(BaseModel):
    title: str
    description_text: str
    required_skills: Optional[str] = None

class JobDescriptionCreate(JobDescriptionBase):
    pass

class JobDescriptionResponse(JobDescriptionBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
