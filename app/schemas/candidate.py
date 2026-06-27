from pydantic import BaseModel
from typing import List, Optional

class CandidateSkillResponse(BaseModel):
    id: int
    skill_name: str

    class Config:
        from_attributes = True

class CandidateResponse(BaseModel):
    id: int
    resume_id: int
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    education: Optional[str] = None
    experience_years: float
    skills: List[CandidateSkillResponse] = []

    class Config:
        from_attributes = True
