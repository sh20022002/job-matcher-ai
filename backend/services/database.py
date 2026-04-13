from pymongo import MongoClient
from typing import Optional, List
from bson import ObjectId
from backend.models.schemas import JobRecord, Resume, ChatSession, TailoredResume, CoverLetter

class Database:
    def __init__(self, mongo_url: str, db_name: str):
        self.mongo_url = mongo_url
        self.db_name = db_name
        self.client = None
        self.db = None
    
    def connect(self):
        """Synchronous connection for startup"""
        self.client = MongoClient(self.mongo_url)
        self.db = self.client[self.db_name]
        
        # Create indexes
        self.db["jobs"].create_index("job_link", unique=True, sparse=True)
        self.db["resumes"].create_index("filename", unique=True, sparse=True)
        self.db["chat_sessions"].create_index("user_id")
    
    async def add_job(self, job: JobRecord) -> str:
        """Add a job to the database"""
        job_dict = job.model_dump(exclude={"id"}, by_alias=True)
        result = await self.db["jobs"].insert_one(job_dict)
        return str(result.inserted_id)
    
    async def get_job(self, job_id: str) -> Optional[JobRecord]:
        """Retrieve a job by ID"""
        job = await self.db["jobs"].find_one({"_id": ObjectId(job_id)})
        if job:
            job["id"] = str(job["_id"])
            return JobRecord(**job)
        return None
    
    async def list_jobs(self, status: Optional[str] = None) -> List[JobRecord]:
        """List all jobs, optionally filtered by status"""
        query = {}
        if status:
            query["status"] = status
        
        jobs = []
        async for job in self.db["jobs"].find(query).sort("discovered_at", -1):
            job["id"] = str(job["_id"])
            jobs.append(JobRecord(**job))
        return jobs
    
    async def update_job(self, job_id: str, updates: dict) -> bool:
        """Update a job record"""
        result = await self.db["jobs"].update_one(
            {"_id": ObjectId(job_id)},
            {"$set": updates}
        )
        return result.modified_count > 0
    
    async def save_resume(self, resume: Resume) -> str:
        """Save a resume"""
        resume_dict = resume.model_dump(exclude={"id"}, by_alias=True)
        result = await self.db["resumes"].insert_one(resume_dict)
        return str(result.inserted_id)
    
    async def get_resume(self, resume_id: str) -> Optional[Resume]:
        """Retrieve a resume by ID"""
        resume = await self.db["resumes"].find_one({"_id": ObjectId(resume_id)})
        if resume:
            resume["id"] = str(resume["_id"])
            return Resume(**resume)
        return None
    
    async def save_chat_session(self, session: ChatSession) -> str:
        """Save or create a chat session"""
        session_dict = session.model_dump(exclude={"id"}, by_alias=True)
        result = await self.db["chat_sessions"].insert_one(session_dict)
        return str(result.inserted_id)
    
    async def get_chat_session(self, session_id: str) -> Optional[ChatSession]:
        """Retrieve a chat session"""
        session = await self.db["chat_sessions"].find_one({"_id": ObjectId(session_id)})
        if session:
            session["id"] = str(session["_id"])
            return ChatSession(**session)
        return None
    
    async def add_message_to_session(self, session_id: str, role: str, content: str) -> bool:
        """Add a message to a chat session"""
        result = await self.db["chat_sessions"].update_one(
            {"_id": ObjectId(session_id)},
            {"$push": {"messages": {"role": role, "content": content}}}
        )
        return result.modified_count > 0
    
    def close(self):
        """Close database connection"""
        if self.client:
            self.client.close()
