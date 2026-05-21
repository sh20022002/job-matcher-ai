"""
Resume Quality Checking API Endpoints
"""

from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Optional
from backend.services.resume_quality_checker import ResumeQualityAgent
from backend.services.pdf_extractor import PDFResumeExtractor


# Pydantic models
class QualityCheckRequest(BaseModel):
    resume_id: str
    resume_content: Dict  # Parsed resume


class QualityScoreResponse(BaseModel):
    overall_score: int
    quality_level: str
    summary: str
    section_scores: Dict[str, int]
    critical_issues: List[str]
    warnings: List[str]
    suggestions: List[str]
    strengths: List[str]
    action_items: List[Dict]


class ImprovementPlanResponse(BaseModel):
    current_score: int
    goal_score: int
    estimated_improvement: int
    timeline: Dict
    phases: List[Dict]


# Router
router = APIRouter(prefix="/api/quality", tags=["resume-quality"])


@router.post("/check-quality", response_model=QualityScoreResponse)
async def check_resume_quality(request: QualityCheckRequest, quality_agent: ResumeQualityAgent):
    """
    Check resume quality and provide scoring and recommendations
    
    Request body:
    {
        "resume_id": "uploaded_resume_id",
        "resume_content": {
            "name": "John Doe",
            "email": "john@example.com",
            ...
        }
    }
    
    Response includes:
    - Overall quality score (0-100)
    - Quality level (Excellent/Good/Fair/Poor/Critical)
    - Critical issues that must be fixed
    - Warnings about potential problems
    - Suggestions for improvement
    - Identified strengths
    - Prioritized action items
    """
    try:
        evaluation = quality_agent.evaluate_resume(request.resume_content)
        
        return QualityScoreResponse(
            overall_score=evaluation["overall_score"],
            quality_level=evaluation["quality_level"],
            summary=evaluation["summary"],
            section_scores=evaluation["section_scores"],
            critical_issues=evaluation["critical_issues"],
            warnings=evaluation["warnings"],
            suggestions=evaluation["suggestions"],
            strengths=evaluation["strengths"],
            action_items=evaluation["action_items"]
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/check-pdf-quality")
async def check_pdf_quality(file: UploadFile = File(...), quality_agent: ResumeQualityAgent = None):
    """
    Extract and check quality of a PDF resume in one call
    
    Upload a PDF file and get quality assessment
    """
    try:
        # Save uploaded file temporarily
        import tempfile
        import os
        
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name
        
        try:
            # Extract resume from PDF
            resume_content = PDFResumeExtractor.extract_from_pdf(tmp_path)
            
            # Check quality
            evaluation = quality_agent.evaluate_resume(resume_content)
            
            return {
                "file": file.filename,
                "quality_assessment": evaluation
            }
            
        finally:
            os.unlink(tmp_path)
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/improvement-plan", response_model=ImprovementPlanResponse)
async def get_improvement_plan(request: QualityCheckRequest, quality_agent: ResumeQualityAgent):
    """
    Generate a detailed improvement plan for resume
    
    Returns:
    - Current and goal scores
    - Phased improvement plan
    - Estimated time for each phase
    """
    try:
        plan = quality_agent.get_improvement_plan(request.resume_content)
        
        return ImprovementPlanResponse(
            current_score=plan["current_score"],
            goal_score=plan["goal_score"],
            estimated_improvement=plan["estimated_improvement"],
            timeline=plan["timeline"],
            phases=plan["phases"]
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/section-score/{section}")
async def check_section_score(section: str, request: QualityCheckRequest, quality_agent: ResumeQualityAgent):
    """
    Check quality score for a specific resume section
    
    Sections: completeness, formatting, content, skills, experience, ats_optimization
    """
    try:
        evaluation = quality_agent.evaluate_resume(request.resume_content)
        
        if section not in evaluation["section_scores"]:
            raise HTTPException(status_code=404, detail=f"Section '{section}' not found")
        
        return {
            "section": section,
            "score": evaluation["section_scores"][section],
            "max_score": 100
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/comparison/{resume_id_1}/{resume_id_2}")
async def compare_resumes(resume_id_1: str, resume_id_2: str, quality_agent: ResumeQualityAgent):
    """
    Compare quality scores between two resumes
    
    Useful for tracking improvement or comparing versions
    """
    try:
        # Retrieve resumes from storage (placeholder)
        resume1 = get_resume_from_storage(resume_id_1)
        resume2 = get_resume_from_storage(resume_id_2)
        
        eval1 = quality_agent.evaluate_resume(resume1)
        eval2 = quality_agent.evaluate_resume(resume2)
        
        return {
            "resume_1": {
                "id": resume_id_1,
                "score": eval1["overall_score"],
                "level": eval1["quality_level"]
            },
            "resume_2": {
                "id": resume_id_2,
                "score": eval2["overall_score"],
                "level": eval2["quality_level"]
            },
            "improvement": eval2["overall_score"] - eval1["overall_score"],
            "comparison": "Better" if eval2["overall_score"] > eval1["overall_score"] else "Worse"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/batch-check")
async def batch_check_quality(resumes: List[Dict], quality_agent: ResumeQualityAgent):
    """
    Check quality of multiple resumes in batch
    
    Useful for checking multiple versions at once
    """
    try:
        results = []
        
        for resume in resumes:
            evaluation = quality_agent.evaluate_resume(resume)
            results.append({
                "resume_id": resume.get("id", "unknown"),
                "score": evaluation["overall_score"],
                "level": evaluation["quality_level"],
                "issues": len(evaluation["critical_issues"])
            })
        
        return {
            "total_checked": len(results),
            "results": results,
            "average_score": sum(r["score"] for r in results) / len(results) if results else 0
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Helper functions (placeholder implementations)
def get_resume_from_storage(resume_id: str) -> Dict:
    """Retrieve resume from storage"""
    # Implementation: Query database or file storage
    return {}
