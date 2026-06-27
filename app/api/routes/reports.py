from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.models.screening_batch import ScreeningBatch
from app.models.candidate import Candidate
from app.models.match_score import MatchScore
from app.models.job_description import JobDescription
from app.schemas.report import ShortlistSummary
from app.schemas.screening import CandidateScreeningResult, MatchScoreResponse
from app.services.report_service import generate_csv_report

router = APIRouter(prefix="/reports", tags=["reports"])

@router.get("/shortlist/{batch_id}", response_model=ShortlistSummary)
def get_shortlist_report(
    batch_id: int,
    jd_id: int = Query(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    batch = db.query(ScreeningBatch).filter(ScreeningBatch.id == batch_id).first()
    jd = db.query(JobDescription).filter(JobDescription.id == jd_id).first()
    
    if not batch:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Batch not found")
    if not jd:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job Description not found")
        
    candidates_list = []
    
    for r in batch.resumes:
        candidate = db.query(Candidate).filter(Candidate.resume_id == r.id).first()
        if not candidate:
            continue
            
        score = db.query(MatchScore).filter(
            MatchScore.candidate_id == candidate.id,
            MatchScore.job_description_id == jd_id
        ).first()
        
        if not score:
            continue
            
        score_resp = MatchScoreResponse(
            id=score.id,
            candidate_id=score.candidate_id,
            job_description_id=score.job_description_id,
            skill_score=score.skill_score,
            experience_score=score.experience_score,
            education_score=score.education_score,
            cert_score=score.cert_score,
            similarity_score=score.similarity_score,
            total_score=score.total_score,
            matched_skills=score.matched_skills,
            missing_skills=score.missing_skills
        )
        
        candidates_list.append(CandidateScreeningResult(
            candidate_id=candidate.id,
            full_name=candidate.full_name,
            email=candidate.email,
            phone=candidate.phone,
            education=candidate.education,
            experience_years=candidate.experience_years,
            score=score_resp
        ))
        
    sorted_candidates = sorted(candidates_list, key=lambda x: x.score.total_score, reverse=True)
    
    return ShortlistSummary(
        batch_id=batch.id,
        job_description_id=jd.id,
        job_title=jd.title,
        total_candidates=len(sorted_candidates),
        candidates=sorted_candidates
    )

@router.get("/shortlist/{batch_id}/csv")
def download_shortlist_csv(
    batch_id: int,
    jd_id: int = Query(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    summary = get_shortlist_report(batch_id=batch_id, jd_id=jd_id, db=db, current_user=current_user)
    
    candidates_data = []
    for cand in summary.candidates:
        candidates_data.append({
            "full_name": cand.full_name,
            "email": cand.email,
            "phone": cand.phone,
            "experience_years": cand.experience_years,
            "score": {
                "skill_score": cand.score.skill_score,
                "experience_score": cand.score.experience_score,
                "education_score": cand.score.education_score,
                "cert_score": cand.score.cert_score,
                "similarity_score": cand.score.similarity_score,
                "total_score": cand.score.total_score,
                "matched_skills": cand.score.matched_skills,
                "missing_skills": cand.score.missing_skills
            }
        })
        
    csv_content = generate_csv_report(candidates_data)
    
    headers = {
        'Content-Disposition': f'attachment; filename="shortlist_report_batch_{batch_id}.csv"'
    }
    return Response(content=csv_content, media_type="text/csv", headers=headers)

@router.get("/candidate/{candidate_id}")
def get_candidate_report(
    candidate_id: int,
    jd_id: int = Query(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    candidate = db.query(Candidate).filter(Candidate.id == candidate_id).first()
    jd = db.query(JobDescription).filter(JobDescription.id == jd_id).first()
    
    if not candidate:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Candidate not found")
    if not jd:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job description not found")
        
    score = db.query(MatchScore).filter(
        MatchScore.candidate_id == candidate.id,
        MatchScore.job_description_id == jd_id
    ).first()
    
    if not score:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Match score not found for this job description")
        
    return {
        "candidate": {
            "id": candidate.id,
            "full_name": candidate.full_name,
            "email": candidate.email,
            "phone": candidate.phone,
            "education": candidate.education,
            "experience_years": candidate.experience_years,
            "extracted_text": candidate.extracted_text
        },
        "score": {
            "skill_score": score.skill_score,
            "experience_score": score.experience_score,
            "education_score": score.education_score,
            "cert_score": score.cert_score,
            "similarity_score": score.similarity_score,
            "total_score": score.total_score,
            "matched_skills": score.matched_skills.split(",") if score.matched_skills else [],
            "missing_skills": score.missing_skills.split(",") if score.missing_skills else []
        }
    }
