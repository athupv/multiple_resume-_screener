from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class JobDescription(Base):
    __tablename__ = "job_descriptions"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description_text = Column(Text, nullable=False)
    required_skills = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    match_scores = relationship("MatchScore", back_populates="job_description", cascade="all, delete-orphan")
