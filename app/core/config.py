import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./resume_screener.db"
    JWT_SECRET_KEY: str = "supersecretjwtkeyforresumescreeningplatform2026!"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REDIS_URL: str = "redis://localhost:6379/0"
    UPLOAD_DIR_RESUMES: str = "uploads/resumes"
    UPLOAD_DIR_JDS: str = "uploads/job_descriptions"
    PORT: int = 8000
    HOST: str = "127.0.0.1"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"

settings = Settings()


os.makedirs(settings.UPLOAD_DIR_RESUMES, exist_ok=True)
os.makedirs(settings.UPLOAD_DIR_JDS, exist_ok=True)
