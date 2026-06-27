import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.core.database import Base, engine
import app.models


from app.api.routes import auth, resumes, job_descriptions, screening, reports


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI-Powered Bulk Resume Screening & JD Matching Platform",
    description="Automates bulk resume parsing and job description matching using hybrid NLP heuristics.",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth.router)
app.include_router(resumes.router)
app.include_router(job_descriptions.router)
app.include_router(screening.router)
app.include_router(reports.router)


static_path = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_path):
    app.mount("/static", StaticFiles(directory=static_path), name="static")

@app.get("/")
def serve_dashboard():
    """Serves the main recruiters interactive dashboard UI."""
    return FileResponse(os.path.join(static_path, "index.html"))
