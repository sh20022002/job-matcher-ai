"""
Resume Tailoring API Endpoints
FastAPI integration for resume tailoring functionality
"""

from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from backend.services.claude_service import ClaudeService
from backend.services.pdf_extractor import PDFResumeExtractor
from backend.services.resume_tailor_engine import TailorEngine


# Pydantic models for API
class MatchedSkill(BaseModel):
    skill: str
    relevance: str  # "high", "medium", "low"


class JobTailorRequest(BaseModel):
    resume_id: str
    job_title: str
    job_description: str
    company: str
    matched_skills: List[str]


class BatchTailorRequest(BaseModel):
    resume_id: str
    jobs: List[JobTailorRequest]


class TailoredResumeResponse(BaseModel):
    job_title: str
    company: str
    tailored_resume_text: str
    matched_skills: List[str]
    changes_made: List[str]
    download_url: Optional[str] = None


class BatchTailorResponse(BaseModel):
    resume_id: str
    total_versions: int
    resumes: List[TailoredResumeResponse]


# Router
router = APIRouter(prefix="/api/tailoring", tags=["resume-tailoring"])


@router.post("/tailor-single", response_model=TailoredResumeResponse)
async def tailor_resume_for_job(request: JobTailorRequest, claude_service: ClaudeService):
    """
    Tailor a resume for a specific job opportunity
    
    Request body:
    {
        "resume_id": "uploaded_resume_id",
        "job_title": "Backend Developer",
        "job_description": "Looking for experienced Python developer...",
        "company": "Tech Company Inc",
        "matched_skills": ["Python", "MongoDB", "Docker"]
    }
    
    Response:
    {
        "job_title": "Backend Developer",
        "company": "Tech Company Inc",
        "tailored_resume_text": "...",
        "matched_skills": ["Python", "MongoDB", "Docker"],
        "changes_made": ["Reordered skills", "Updated summary"],
        "download_url": "/api/download-resume/xyz123"
    }
    """
    try:
        # Retrieve uploaded resume from storage
        resume_content = get_resume_from_storage(request.resume_id)
        
        if not resume_content:
            raise HTTPException(status_code=404, detail="Resume not found")
        
        # Create tailor engine
        tailor_engine = TailorEngine(claude_service=claude_service)
        
        # Tailor resume
        result = tailor_engine.tailor_for_job(
            base_resume=resume_content,
            job_description=request.job_description,
            matched_skills=request.matched_skills
        )
        
        # Save tailored version
        download_url = save_tailored_resume(
            resume_id=request.resume_id,
            job_title=request.job_title,
            tailored_text=result['rendered_text']
        )
        
        return TailoredResumeResponse(
            job_title=request.job_title,
            company=request.company,
            tailored_resume_text=result['rendered_text'],
            matched_skills=request.matched_skills,
            changes_made=result.get('tailored_sections', []),
            download_url=download_url
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/tailor-batch", response_model=BatchTailorResponse)
async def tailor_resume_batch(request: BatchTailorRequest, claude_service: ClaudeService):
    """
    Generate tailored resume versions for multiple job opportunities
    
    Request body:
    {
        "resume_id": "uploaded_resume_id",
        "jobs": [
            {
                "resume_id": "uploaded_resume_id",
                "job_title": "Backend Developer",
                "job_description": "...",
                "company": "Company A",
                "matched_skills": ["Python", "MongoDB"]
            },
            {
                "resume_id": "uploaded_resume_id",
                "job_title": "Frontend Developer",
                "job_description": "...",
                "company": "Company B",
                "matched_skills": ["JavaScript", "React"]
            }
        ]
    }
    
    Response:
    {
        "resume_id": "uploaded_resume_id",
        "total_versions": 2,
        "resumes": [
            {
                "job_title": "Backend Developer",
                "company": "Company A",
                "tailored_resume_text": "...",
                "matched_skills": ["Python", "MongoDB"],
                "changes_made": ["..."],
                "download_url": "/api/download-resume/xyz123"
            },
            {...}
        ]
    }
    """
    try:
        # Retrieve base resume
        resume_content = get_resume_from_storage(request.resume_id)
        
        if not resume_content:
            raise HTTPException(status_code=404, detail="Resume not found")
        
        # Create tailor engine
        tailor_engine = TailorEngine(claude_service=claude_service)
        
        tailored_resumes = []
        
        for job in request.jobs:
            # Tailor for this job
            result = tailor_engine.tailor_for_job(
                base_resume=resume_content,
                job_description=job.job_description,
                matched_skills=job.matched_skills
            )
            
            # Save tailored version
            download_url = save_tailored_resume(
                resume_id=request.resume_id,
                job_title=job.job_title,
                tailored_text=result['rendered_text']
            )
            
            tailored_resumes.append(
                TailoredResumeResponse(
                    job_title=job.job_title,
                    company=job.company,
                    tailored_resume_text=result['rendered_text'],
                    matched_skills=job.matched_skills,
                    changes_made=result.get('tailored_sections', []),
                    download_url=download_url
                )
            )
        
        return BatchTailorResponse(
            resume_id=request.resume_id,
            total_versions=len(tailored_resumes),
            resumes=tailored_resumes
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/preview/{resume_id}/{job_id}")
async def preview_tailored_resume(resume_id: str, job_id: str):
    """
    Get preview of tailored resume for a job
    
    Returns HTML preview of the tailored resume
    """
    try:
        # Retrieve tailored resume
        tailored_resume = get_tailored_resume(resume_id, job_id)
        
        if not tailored_resume:
            raise HTTPException(status_code=404, detail="Tailored resume not found")
        
        # Return as HTML for preview
        return {
            "preview_html": convert_text_to_html(tailored_resume['text']),
            "metadata": tailored_resume['metadata']
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/download/{resume_id}/{job_id}")
async def download_tailored_resume(resume_id: str, job_id: str):
    """
    Download tailored resume as file
    
    Supports: .txt, .docx, .pdf
    """
    try:
        # Retrieve tailored resume
        tailored_resume = get_tailored_resume(resume_id, job_id)
        
        if not tailored_resume:
            raise HTTPException(status_code=404, detail="Tailored resume not found")
        
        # Return file download
        return FileResponse(
            path=tailored_resume['file_path'],
            media_type="application/octet-stream",
            filename=f"resume_{resume_id}_{job_id}.txt"
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/stats/{resume_id}")
async def get_tailoring_stats(resume_id: str):
    """
    Get statistics about resume tailorings
    
    Returns number of tailored versions, skills variations, etc.
    """
    try:
        stats = get_resume_tailoring_stats(resume_id)
        return stats
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Helper functions (to be implemented in production)

def get_resume_from_storage(resume_id: str) -> dict:
    """Retrieve parsed resume from storage"""
    # Implementation: Query database or file storage
    # For now: placeholder
    return {}


def save_tailored_resume(resume_id: str, job_title: str, tailored_text: str) -> str:
    """Save tailored resume and return download URL"""
    # Implementation: Save to storage and return URL
    # For now: placeholder
    return f"/api/download-resume/{resume_id}_{job_title}"


def get_tailored_resume(resume_id: str, job_id: str) -> dict:
    """Retrieve tailored resume from storage"""
    # Implementation: Query storage
    # For now: placeholder
    return None


def get_resume_tailoring_stats(resume_id: str) -> dict:
    """Get statistics about resume tailorings"""
    # Implementation: Query statistics
    # For now: placeholder
    return {
        "total_versions": 0,
        "unique_skills": [],
        "companies_targeted": []
    }


def convert_text_to_html(text: str) -> str:
    """Convert plain text resume to HTML for preview"""
    # Implementation: Convert text with styling
    # For now: simple conversion
    html = "<pre>" + text.replace("<", "&lt;").replace(">", "&gt;") + "</pre>"
    return html


# Add to FastAPI app in main.py:
# app.include_router(router)
