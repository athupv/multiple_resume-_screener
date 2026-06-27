from pydantic import BaseModel
from typing import List
from app.schemas.screening import CandidateScreeningResult

class ShortlistSummary(BaseModel):
    batch_id: int
    job_description_id: int
    job_title: str
    total_candidates: int
    candidates: List[CandidateScreeningResult]
