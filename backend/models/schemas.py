from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional
from enum import Enum

class MatchStatus(str, Enum):
    PENDING = "pending"
    MATCHED = "matched"
    APPLIED = "applied"
    REJECTED = "rejected"

class Resume(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    filename: str
    content: dict  # JSON extracted from PDF
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True

class GitHubProject(BaseModel):
    repo_name: str
    url: str
    description: str
    learnings: List[str]
    problems_solved: List[str]

class TailoredResume(BaseModel):
    job_id: str
    job_link: str
    job_title: str
    company: str
    matched_skills: List[str]
    original_resume_id: str
    tailored_content: dict  # Modified resume content
    resume_changes: str  # What was changed
    created_at: datetime = Field(default_factory=datetime.utcnow)

class CoverLetter(BaseModel):
    job_id: str
    tailored_resume_id: str
    content: str
    key_points: List[str]
    generated_at: datetime = Field(default_factory=datetime.utcnow)

class JobRecord(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    job_link: str
    job_title: str
    company: str
    description: str
    required_skills: List[str]
    status: MatchStatus = MatchStatus.PENDING
    match_score: float = 0.0
    tailored_resume: Optional[TailoredResume] = None
    cover_letter: Optional[CoverLetter] = None
    github_projects: List[GitHubProject] = []
    notes: str = ""
    application_link: Optional[str] = None
    discovered_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True

class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class ChatSession(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    user_id: str
    messages: List[ChatMessage] = []
    current_job: Optional[str] = None  # Current job being processed
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True
