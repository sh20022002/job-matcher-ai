from fastapi import FastAPI, UploadFile, File, HTTPException, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import json
from pathlib import Path
from datetime import datetime

from backend.config import get_settings
from backend.models.schemas import JobRecord, Resume, ChatSession, MatchStatus
from backend.services.claude_service import ClaudeService
from backend.services.pdf_extractor import PDFResumeExtractor
from backend.services.github_service import GitHubService
from backend.services.whatsapp_scraper import WhatsAppScraper
from backend.services.database import Database

# Initialize
settings = get_settings()
app = FastAPI(title="Job Matcher AI", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Services
claude_service = ClaudeService(settings.claude_api_key)
github_service = GitHubService(settings.github_token, settings.github_username)
db = Database(settings.mongodb_url, settings.database_name)

@app.on_event("startup")
async def startup():
    """Initialize database on startup"""
    db.connect()
    print("Database connected")

@app.on_event("shutdown")
async def shutdown():
    """Close database on shutdown"""
    db.close()
    print("Database closed")

# ==================== API Endpoints ====================

@app.post("/api/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    """Upload and process a resume PDF"""
    try:
        # Save uploaded file
        upload_dir = Path("data/resumes")
        upload_dir.mkdir(parents=True, exist_ok=True)
        
        file_path = upload_dir / file.filename
        with open(file_path, "wb") as f:
            f.write(await file.read())
        
        # Extract content
        content = PDFResumeExtractor.extract_from_pdf(str(file_path))
        
        # Save to database
        resume = Resume(filename=file.filename, content=content)
        resume_id = await db.save_resume(resume)
        
        return {
            "success": True,
            "resume_id": resume_id,
            "filename": file.filename,
            "content": content
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/api/scrape-whatsapp")
async def scrape_whatsapp():
    """Scrape WhatsApp chats for job links"""
    try:
        scraper = WhatsAppScraper()
        results = scraper.scrape_two_chats(
            settings.whatsapp_chat_1_name,
            settings.whatsapp_chat_2_name
        )
        scraper.close()
        
        # Extract unique job links
        all_jobs = []
        for chat_name, chat_data in results.items():
            for link, context in chat_data["job_links"]:
                all_jobs.append({
                    "link": link,
                    "source_chat": chat_name,
                    "context": context
                })
        
        return {
            "success": True,
            "jobs_found": len(all_jobs),
            "jobs": all_jobs
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/api/process-job")
async def process_job(job_link: str, resume_id: str):
    """Process a job and tailor resume/create cover letter"""
    try:
        # Get resume
        resume = await db.get_resume(resume_id)
        if not resume:
            raise HTTPException(status_code=404, detail="Resume not found")
        
        # For demo, extract basic job info from link
        job_record = JobRecord(
            job_link=job_link,
            job_title="Job Title from Link",
            company="Company Name",
            description="Job description extracted from link",
            required_skills=[]
        )
        
        # Match skills
        match_result = claude_service.match_job_skills(
            resume.content,
            job_record.description
        )
        
        job_record.match_score = match_result.get("match_score", 0)
        matched_skills = match_result.get("matched_skills", [])
        
        # Tailor resume
        tailored = claude_service.tailor_resume(
            resume.content,
            job_record.description,
            matched_skills
        )
        
        # Fetch GitHub projects
        github_projects = github_service.get_top_repos(3)
        enriched_projects = [
            github_service.extract_learnings_and_problems(repo)
            for repo in github_projects
        ]
        
        # Generate cover letter
        cover_letter_result = claude_service.generate_cover_letter(
            resume.content,
            job_record.description,
            job_record.company,
            job_record.job_title,
            enriched_projects
        )
        
        # Save to database
        job_id = await db.add_job(job_record)
        
        return {
            "success": True,
            "job_id": job_id,
            "match_score": match_result.get("match_score"),
            "matched_skills": matched_skills,
            "tailored_resume": tailored,
            "cover_letter": cover_letter_result,
            "github_projects": enriched_projects
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/api/jobs")
async def list_jobs(status: str = None):
    """List all tracked jobs"""
    jobs = await db.list_jobs(status)
    return {"jobs": [job.model_dump() for job in jobs]}

@app.put("/api/jobs/{job_id}")
async def update_job_status(job_id: str, status: MatchStatus, notes: str = ""):
    """Update job status"""
    success = await db.update_job(job_id, {"status": status, "notes": notes})
    if not success:
        raise HTTPException(status_code=404, detail="Job not found")
    return {"success": True}

@app.get("/api/github-projects")
async def get_github_projects():
    """Get GitHub projects for this user"""
    projects = github_service.get_top_repos(3)
    return {
        "projects": [
            github_service.extract_learnings_and_problems(p)
            for p in projects
        ]
    }

@app.websocket("/api/chat")
async def chat_endpoint(websocket: WebSocket):
    """WebSocket for chatting with Claude agent"""
    await websocket.accept()
    
    session_id = None
    session = None
    
    try:
        while True:
            data = await websocket.receive_text()
            message_data = json.loads(data)
            user_message = message_data.get("message", "")
            
            # Create session if needed
            if not session_id:
                session = ChatSession(user_id="user_default", messages=[])
                session_id = await db.save_chat_session(session)
            
            # Add user message to session
            await db.add_message_to_session(session_id, "user", user_message)
            
            # Get Claude response
            messages = [
                {"role": "user", "content": user_message}
            ]
            
            assistant_response = claude_service.chat_with_agent(messages)
            
            # Add assistant response
            await db.add_message_to_session(session_id, "assistant", assistant_response)
            
            # Send response to client
            await websocket.send_json({
                "role": "assistant",
                "content": assistant_response
            })
    
    except Exception as e:
        print(f"WebSocket error: {e}")

# Health check
@app.get("/api/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=settings.backend_port)
