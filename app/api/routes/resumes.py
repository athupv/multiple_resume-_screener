from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, status
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from app.core.database import get_db
from app.core.config import settings
from app.api.dependencies import get_current_user
from app.models.user import User
from app.models.screening_batch import ScreeningBatch
from app.models.resume import Resume
from app.schemas.screening import ScreeningBatchResponse
from app.services.file_service import save_uploaded_file

router = APIRouter(prefix="/resumes", tags=["resumes"])

@router.post("/upload", response_model=ScreeningBatchResponse)
def upload_resumes(
    files: List[UploadFile] = File(...),
    batch_name: Optional[str] = Form(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not files or len(files) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No files uploaded"
        )
        

    for f in files:
        ext = f.filename.split(".")[-1].lower()
        if ext not in ["pdf", "docx"]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Unsupported file type for {f.filename}. Only PDF and DOCX files are allowed."
            )
            

    name = batch_name or f"Batch - {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}"
    batch = ScreeningBatch(
        batch_name=name,
        uploaded_by=current_user.id,
        status="pending"
    )
    db.add(batch)
    db.commit()
    db.refresh(batch)
    

    for f in files:

        saved_path = save_uploaded_file(f, settings.UPLOAD_DIR_RESUMES)
        
        resume = Resume(
            file_name=f.filename,
            file_path=saved_path,
            batch_id=batch.id
        )
        db.add(resume)
        
    db.commit()
    db.refresh(batch)
    
    return batch

@router.get("/", response_model=List[ScreeningBatchResponse])
def get_batches(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(ScreeningBatch).order_by(ScreeningBatch.created_at.desc()).all()

@router.get("/{batch_id}", response_model=ScreeningBatchResponse)
def get_batch(
    batch_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    batch = db.query(ScreeningBatch).filter(ScreeningBatch.id == batch_id).first()
    if not batch:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Batch not found"
        )
    return batch
