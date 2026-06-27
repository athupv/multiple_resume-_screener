from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from app.schemas.resume import ResumeResponse

class ScreeningStartRequest(BaseModel):
    batch_id: int
    job_description_id: int

class ScreeningBatchResponse(BaseModel):
    id: int
    batch_name: str
    uploaded_by: Optional[int]
    created_at: datetime
    status: str
    resumes: List[ResumeResponse] = []

    class Config:
        from_attributes = True

class MatchScoreResponse(BaseModel):
    id: int
    candidate_id: int
    job_description_id: int
    skill_score: float
    experience_score: float
    education_score: float
    cert_score: float
    similarity_score: float
    total_score: float
    matched_skills: Optional[str] = None
    missing_skills: Optional[str] = None

    class Config:
        from_attributes = True

class CandidateScreeningResult(BaseModel):
    candidate_id: int
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    education: Optional[str] = None
    experience_years: float
    score: MatchScoreResponse

    class Config:
        from_attributes = True

class BatchScreeningResults(BaseModel):
    batch_id: int
    batch_name: str
    status: str
    results: List[CandidateScreeningResult] = []
