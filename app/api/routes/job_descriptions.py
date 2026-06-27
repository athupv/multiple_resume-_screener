from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.models.job_description import JobDescription
from app.schemas.job_description import JobDescriptionCreate, JobDescriptionResponse

router = APIRouter(prefix="/job-descriptions", tags=["job-descriptions"])

@router.post("/", response_model=JobDescriptionResponse)
def create_job_description(
    jd_in: JobDescriptionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    jd = JobDescription(
        title=jd_in.title,
        description_text=jd_in.description_text,
        required_skills=jd_in.required_skills
    )
    db.add(jd)
    db.commit()
    db.refresh(jd)
    return jd

@router.get("/", response_model=List[JobDescriptionResponse])
def get_job_descriptions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(JobDescription).order_by(JobDescription.created_at.desc()).all()

@router.get("/{id}", response_model=JobDescriptionResponse)
def get_job_description(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    jd = db.query(JobDescription).filter(JobDescription.id == id).first()
    if not jd:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job description not found"
        )
    return jd
