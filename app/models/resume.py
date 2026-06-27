from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True, index=True)
    file_name = Column(String, nullable=False)
    file_path = Column(String, nullable=False)
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    batch_id = Column(Integer, ForeignKey("screening_batches.id"), nullable=False)

    batch = relationship("ScreeningBatch", back_populates="resumes")
    candidate = relationship("Candidate", uselist=False, back_populates="resume", cascade="all, delete-orphan")
