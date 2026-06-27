from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db, SessionLocal
from app.api.dependencies import get_current_user
from app.models.user import User
from app.models.screening_batch import ScreeningBatch
from app.models.resume import Resume
from app.models.job_description import JobDescription
from app.models.candidate import Candidate, CandidateSkill
from app.models.match_score import MatchScore
from app.schemas.screening import (
    ScreeningStartRequest, 
    BatchScreeningResults, 
    CandidateScreeningResult, 
    MatchScoreResponse
)
from app.utils.pdf_reader import extract_text_from_pdf
from app.utils.docx_reader import extract_text_from_docx
from app.services.resume_parser import parse_resume
from app.services.skill_extractor import extract_skills
from app.services.jd_matcher import extract_jd_skills, match_skills
from app.services.scoring_service import calculate_match_scores
from app.services.ranking_service import rank_candidates

router = APIRouter(prefix="/screening", tags=["screening"])

def process_screening_batch_bg(batch_id: int, jd_id: int):
    """
    Background worker task to parse resumes and compute scores.
    Uses a fresh DB session context since it executes outside request cycle.
    """
    db = SessionLocal()
    batch = None
    try:
        batch = db.query(ScreeningBatch).filter(ScreeningBatch.id == batch_id).first()
        jd = db.query(JobDescription).filter(JobDescription.id == jd_id).first()
        
        if not batch or not jd:
            return
            
        batch.status = "processing"
        db.commit()
        
        jd_skills = extract_jd_skills(jd.description_text, jd.required_skills)
        
        for resume in batch.resumes:

            text = ""
            ext = resume.file_name.split(".")[-1].lower()
            if ext == "pdf":
                text = extract_text_from_pdf(resume.file_path)
            elif ext == "docx":
                text = extract_text_from_docx(resume.file_path)
                

            parsed = parse_resume(text)
            

            candidate = db.query(Candidate).filter(Candidate.resume_id == resume.id).first()
            if not candidate:
                candidate = Candidate(
                    resume_id=resume.id,
                    full_name=parsed["full_name"],
                    email=parsed["email"],
                    phone=parsed["phone"],
                    education=parsed["education"],
                    experience_years=parsed["experience_years"],
                    extracted_text=parsed["extracted_text"]
                )
                db.add(candidate)
                db.commit()
                db.refresh(candidate)
            else:
                candidate.full_name = parsed["full_name"]
                candidate.email = parsed["email"]
                candidate.phone = parsed["phone"]
                candidate.education = parsed["education"]
                candidate.experience_years = parsed["experience_years"]
                candidate.extracted_text = parsed["extracted_text"]
                db.commit()
                

            db.query(CandidateSkill).filter(CandidateSkill.candidate_id == candidate.id).delete()
            cand_skills = extract_skills(parsed["extracted_text"])
            for sk in cand_skills:
                db.add(CandidateSkill(candidate_id=candidate.id, skill_name=sk))
            db.commit()
            

            matching = match_skills(cand_skills, jd_skills)
            scores = calculate_match_scores(
                candidate_skills=cand_skills,
                jd_skills=jd_skills,
                candidate_experience=candidate.experience_years,
                jd_text=jd.description_text,
                candidate_education_text=candidate.education,
                candidate_raw_text=parsed["extracted_text"]
            )
            

            db_score = db.query(MatchScore).filter(
                MatchScore.candidate_id == candidate.id,
                MatchScore.job_description_id == jd.id
            ).first()
            
            matched_str = ",".join(matching["matched_skills"])
            missing_str = ",".join(matching["missing_skills"])
            
            if not db_score:
                db_score = MatchScore(
                    candidate_id=candidate.id,
                    job_description_id=jd.id,
                    skill_score=scores["skill_score"],
                    experience_score=scores["experience_score"],
                    education_score=scores["education_score"],
                    cert_score=scores["cert_score"],
                    similarity_score=scores["similarity_score"],
                    total_score=scores["total_score"],
                    matched_skills=matched_str,
                    missing_skills=missing_str
                )
                db.add(db_score)
            else:
                db_score.skill_score = scores["skill_score"]
                db_score.experience_score = scores["experience_score"]
                db_score.education_score = scores["education_score"]
                db_score.cert_score = scores["cert_score"]
                db_score.similarity_score = scores["similarity_score"]
                db_score.total_score = scores["total_score"]
                db_score.matched_skills = matched_str
                db_score.missing_skills = missing_str
                
            db.commit()
            
        batch.status = "completed"
        db.commit()
    except Exception as e:
        print(f"Error processing batch {batch_id} in background: {e}")
        if batch:
            batch.status = "failed"
            db.commit()
    finally:
        db.close()

@router.post("/start")
def start_screening(
    req: ScreeningStartRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    batch = db.query(ScreeningBatch).filter(ScreeningBatch.id == req.batch_id).first()
    jd = db.query(JobDescription).filter(JobDescription.id == req.job_description_id).first()
    
    if not batch:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Batch not found")
    if not jd:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job Description not found")
        
    batch.status = "processing"
    db.commit()
    

    background_tasks.add_task(process_screening_batch_bg, batch.id, jd.id)
    
    return {"message": "Screening started successfully", "batch_id": batch.id}

@router.get("/{batch_id}/status")
def get_screening_status(
    batch_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    batch = db.query(ScreeningBatch).filter(ScreeningBatch.id == batch_id).first()
    if not batch:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Batch not found")
    return {"batch_id": batch.id, "status": batch.status}

@router.get("/{batch_id}/results", response_model=BatchScreeningResults)
def get_screening_results(
    batch_id: int,
    jd_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    batch = db.query(ScreeningBatch).filter(ScreeningBatch.id == batch_id).first()
    if not batch:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Batch not found")
        
    results_list = []
    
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
        
        results_list.append(CandidateScreeningResult(
            candidate_id=candidate.id,
            full_name=candidate.full_name,
            email=candidate.email,
            phone=candidate.phone,
            education=candidate.education,
            experience_years=candidate.experience_years,
            score=score_resp
        ))
        

    sorted_results = sorted(results_list, key=lambda x: x.score.total_score, reverse=True)
    
    return BatchScreeningResults(
        batch_id=batch.id,
        batch_name=batch.batch_name,
        status=batch.status,
        results=sorted_results
    )
