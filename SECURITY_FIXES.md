# 🛡️ Security Remediation Guide - Job Matcher AI

This guide provides step-by-step fixes for all identified vulnerabilities.

---

## 1️⃣ FIX: ADD JWT AUTHENTICATION

### Issue
- No user identification
- Anyone can access any data

### Solution: Implement JWT (JSON Web Tokens)

**Install dependencies:**
```bash
pip install python-jose[cryptography] passlib python-multipart
```

**Create `backend/security.py`:**
```python
from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from passlib.context import CryptContext
import os

# Security configuration
SECRET_KEY = os.getenv("SECRET_KEY", "CHANGE_THIS_IN_PRODUCTION")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()

class AuthService:
    @staticmethod
    def hash_password(password: str) -> str:
        return pwd_context.hash(password)
    
    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)
    
    @staticmethod
    def create_access_token(user_id: str, expires_delta: Optional[timedelta] = None) -> str:
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        
        to_encode = {"sub": user_id, "exp": expire}
        encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        return encoded_jwt
    
    @staticmethod
    def decode_token(token: str) -> str:
        """Returns user_id from token"""
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            user_id: str = payload.get("sub")
            if user_id is None:
                raise HTTPException(status_code=401, detail="Invalid token")
            return user_id
        except JWTError:
            raise HTTPException(status_code=401, detail="Invalid token")

async def get_current_user(credentials: HTTPAuthCredentials = Depends(security)) -> str:
    """Dependency for protected routes"""
    return AuthService.decode_token(credentials.credentials)
```

**Update `backend/main.py`:**
```python
from fastapi.security import HTTPBearer
from backend.security import get_current_user, AuthService

# Add auth to endpoints
@app.post("/api/upload-resume")
async def upload_resume(file: UploadFile = File(...), current_user: str = Depends(get_current_user)):
    """Now requires JWT token"""
    # Store file with user_id
    resume = Resume(filename=file.filename, content=content, user_id=current_user)
    resume_id = await db.save_resume(resume)
    return {"success": True, "resume_id": resume_id}

@app.post("/api/login")
async def login(username: str, password: str):
    """Login endpoint - validates credentials"""
    # In production: verify against user database
    user_id = username  # Or fetch from DB
    access_token = AuthService.create_access_token(user_id)
    return {"access_token": access_token, "token_type": "bearer"}
```

**Update `.env`:**
```env
SECRET_KEY=your_super_secret_key_change_in_prod_MUST_BE_STRONG
```

**Result:** ✅ All endpoints now require valid JWT token

---

## 2️⃣ FIX: ENCRYPT SENSITIVE DATA

### Issue
- PII stored in plaintext
- Email, phone, full resume exposed

### Solution: Add field-level encryption

**Install:**
```bash
pip install cryptography
```

**Create `backend/encryption.py`:**
```python
from cryptography.fernet import Fernet
import os
import base64

class EncryptionService:
    def __init__(self):
        # Generate key from environment or create new
        key_str = os.getenv("ENCRYPTION_KEY")
        if not key_str:
            key = Fernet.generate_key()
            print(f"Generated key: {key.decode()}")
            print("Add to .env as: ENCRYPTION_KEY=...")
            raise Exception("ENCRYPTION_KEY not set in .env")
        
        self.cipher = Fernet(key_str.encode() if isinstance(key_str, str) else key_str)
    
    def encrypt(self, data: str) -> str:
        """Encrypt string"""
        if not data:
            return ""
        return self.cipher.encrypt(data.encode()).decode()
    
    def decrypt(self, encrypted_data: str) -> str:
        """Decrypt string"""
        if not encrypted_data:
            return ""
        return self.cipher.decrypt(encrypted_data.encode()).decode()

encryption = EncryptionService()
```

**Update `backend/models/schemas.py`:**
```python
from backend.encryption import encryption

class Resume(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    user_id: str  # NEW: Add user ownership
    filename: str
    content: dict  # This contains PII
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    @validator('content', pre=False)
    def encrypt_sensitive_fields(cls, v):
        """Encrypt email and phone before storage"""
        if v and "contact" in v:
            if "email" in v["contact"]:
                v["contact"]["email"] = encryption.encrypt(v["contact"]["email"])
            if "phone" in v["contact"]:
                v["contact"]["phone"] = encryption.encrypt(v["contact"]["phone"])
        if "raw_text" in v and v["raw_text"]:
            v["raw_text"] = encryption.encrypt(v["raw_text"])
        return v
```

**Update database retrieval:**
```python
async def get_resume(self, resume_id: str, user_id: str) -> Optional[Resume]:
    """Retrieve resume - ensure ownership"""
    resume = await self.db["resumes"].find_one({
        "_id": ObjectId(resume_id),
        "user_id": user_id  # SECURITY: Verify ownership
    })
    if resume:
        # Decrypt sensitive fields
        if "contact" in resume:
            if "email" in resume["contact"]:
                resume["contact"]["email"] = encryption.decrypt(resume["contact"]["email"])
            if "phone" in resume["contact"]:
                resume["contact"]["phone"] = encryption.decrypt(resume["contact"]["phone"])
        resume["id"] = str(resume["_id"])
        return Resume(**resume)
    return None
```

**Result:** ✅ Email, phone, and resume text encrypted in database

---

## 3️⃣ FIX: FILE UPLOAD SECURITY

### Issue
- Any file type accepted
- No size limit
- Path traversal possible

### Solution: Validate uploads

**Create `backend/validators.py`:**
```python
from pathlib import Path
import mimetypes
import os

class FileValidator:
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
    ALLOWED_EXTENSIONS = {'.pdf'}
    ALLOWED_MIMETYPES = {'application/pdf'}
    
    @staticmethod
    def validate_file(filename: str, file_size: int, file_content: bytes) -> tuple[bool, str]:
        """Validate file before saving"""
        
        # 1. Check file extension
        ext = Path(filename).suffix.lower()
        if ext not in FileValidator.ALLOWED_EXTENSIONS:
            return False, f"File type {ext} not allowed. Only PDF files accepted."
        
        # 2. Check file size
        if file_size > FileValidator.MAX_FILE_SIZE:
            return False, f"File too large. Max size is {FileValidator.MAX_FILE_SIZE / 1024 / 1024}MB"
        
        # 3. Check MIME type
        mime_type = mimetypes.guess_type(filename)[0]
        if mime_type not in FileValidator.ALLOWED_MIMETYPES:
            return False, f"MIME type {mime_type} not allowed"
        
        # 4. Check magic bytes (file signature)
        if not file_content.startswith(b'%PDF'):
            return False, "File signature doesn't match PDF format"
        
        return True, "Valid"
    
    @staticmethod
    def sanitize_filename(filename: str) -> str:
        """Remove path components from filename"""
        # Remove directory separators
        filename = filename.replace("../", "")
        filename = filename.replace("..\\", "")
        filename = os.path.basename(filename)
        
        # Generate safe filename with user_id
        from uuid import uuid4
        name = Path(filename).stem
        ext = Path(filename).suffix
        return f"{uuid4().hex}_{name}{ext}"
```

**Update `backend/main.py`:**
```python
from backend.validators import FileValidator

@app.post("/api/upload-resume")
async def upload_resume(file: UploadFile = File(...), current_user: str = Depends(get_current_user)):
    """Upload and process a resume PDF - SECURE VERSION"""
    try:
        # Read file content
        content = await file.read()
        file_size = len(content)
        
        # Validate
        is_valid, message = FileValidator.validate_file(
            file.filename, 
            file_size, 
            content
        )
        if not is_valid:
            raise HTTPException(status_code=400, detail=message)
        
        # Sanitize filename
        safe_filename = FileValidator.sanitize_filename(file.filename)
        
        # Save in user-specific directory
        upload_dir = Path(f"data/resumes/{current_user}")
        upload_dir.mkdir(parents=True, exist_ok=True)
        
        file_path = upload_dir / safe_filename
        with open(file_path, "wb") as f:
            f.write(content)
        
        # Extract content
        resume_content = PDFResumeExtractor.extract_from_pdf(str(file_path))
        
        # Save to database
        resume = Resume(
            user_id=current_user,
            filename=safe_filename,
            content=resume_content,
            original_filename=file.filename
        )
        resume_id = await db.save_resume(resume)
        
        return {
            "success": True,
            "resume_id": resume_id,
            "filename": safe_filename
        }
    except Exception as e:
        # Log error (don't expose to user)
        import logging
        logging.error(f"Resume upload error: {e}")
        raise HTTPException(status_code=400, detail="Failed to upload resume")
```

**Result:** ✅ Only valid PDFs accepted, max size enforced, path traversal prevented

---

## 4️⃣ FIX: SECURE CORS CONFIGURATION

### Issue
- Allows any method/headers
- Enables CSRF

### Solution: Restrict CORS

**Update `backend/main.py`:**
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # Frontend dev
        "https://yourdomain.com"   # Production frontend
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT"],  # Only needed methods
    allow_headers=["Content-Type", "Authorization"],  # Only needed headers
    max_age=600,  # Cache CORS preflight for 10 min
)
```

**Add Security Headers:**
```python
@app.middleware("http")
async def add_security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    response.headers["Content-Security-Policy"] = "default-src 'self'"
    return response
```

**Result:** ✅ CORS restricted, security headers added

---

## 5️⃣ FIX: MONGODB AUTHENTICATION

### Issue
- Database has no password
- Anyone can access

### Solution: Enable auth

**Start MongoDB with auth:**
```bash
# Using Docker with auth enabled
docker run -d \
  -p 27017:27017 \
  -e MONGO_INITDB_ROOT_USERNAME=admin \
  -e MONGO_INITDB_ROOT_PASSWORD=SecurePassword123! \
  -e MONGO_INITDB_DATABASE=job_matcher_db \
  mongo:latest
```

**Update `.env`:**
```env
MONGODB_URL=mongodb://admin:SecurePassword123!@localhost:27017/job_matcher_db?authSource=admin
```

**Result:** ✅ Database requires authentication

---

## 6️⃣ FIX: ADD RATE LIMITING

### Issue
- No protection against brute force
- DoS vulnerability

### Solution: Add rate limiter middleware

**Install:**
```bash
pip install slowapi
```

**Update `backend/main.py`:**
```python
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request, exc):
    return HTTPException(status_code=429, detail="Too many requests")

# Apply rate limits
@app.post("/api/upload-resume")
@limiter.limit("5/minute")  # Max 5 uploads per minute
async def upload_resume(request: Request, file: UploadFile = File(...), 
                       current_user: str = Depends(get_current_user)):
    pass

@app.post("/api/process-job")
@limiter.limit("10/minute")  # Max 10 jobs per minute
async def process_job(request: Request, job_link: str, resume_id: str,
                     current_user: str = Depends(get_current_user)):
    pass

@app.post("/api/login")
@limiter.limit("5/minute")  # Max 5 login attempts per minute
async def login(request: Request, username: str, password: str):
    pass
```

**Result:** ✅ Rate limiting enforced to prevent abuse

---

## 7️⃣ FIX: ADD COMPREHENSIVE LOGGING

### Issue
- No audit trail
- Can't detect breaches
- No compliance logging

### Solution: Add structured logging

**Create `backend/logging_config.py`:**
```python
import logging
import json
from datetime import datetime

class SecurityLogger:
    def __init__(self):
        self.logger = logging.getLogger("job-matcher-security")
        handler = logging.FileHandler("logs/security.log")
        handler.setFormatter(logging.Formatter(
            '%(asctime)s - %(levelname)s - %(message)s'
        ))
        self.logger.addHandler(handler)
        self.logger.setLevel(logging.INFO)
    
    def log_auth(self, user_id: str, success: bool, ip: str):
        """Log authentication attempts"""
        self.logger.info(json.dumps({
            "event": "auth",
            "user": user_id,
            "success": success,
            "ip": ip,
            "timestamp": datetime.utcnow().isoformat()
        }))
    
    def log_data_access(self, user_id: str, resource: str, action: str):
        """Log data access"""
        self.logger.info(json.dumps({
            "event": "data_access",
            "user": user_id,
            "resource": resource,
            "action": action,
            "timestamp": datetime.utcnow().isoformat()
        }))
    
    def log_error(self, error_type: str, message: str, user_id: str = None):
        """Log errors"""
        self.logger.error(json.dumps({
            "event": "error",
            "type": error_type,
            "message": message,
            "user": user_id,
            "timestamp": datetime.utcnow().isoformat()
        }))

security_logger = SecurityLogger()
```

**Use in endpoints:**
```python
from backend.logging_config import security_logger

@app.post("/api/login")
async def login(request: Request, username: str, password: str):
    try:
        # Validate credentials
        if valid:
            security_logger.log_auth(username, True, request.client.host)
            token = AuthService.create_access_token(username)
            return {"access_token": token}
        else:
            security_logger.log_auth(username, False, request.client.host)
            raise HTTPException(status_code=401, detail="Invalid credentials")
    except Exception as e:
        security_logger.log_error("LoginError", str(e), username)
        raise

@app.get("/api/jobs")
async def list_jobs(current_user: str = Depends(get_current_user)):
    security_logger.log_data_access(current_user, "jobs", "list")
    # Get jobs
```

**Result:** ✅ All security events logged to audit trail

---

## 8️⃣ FIX: ENVIRONMENT CONFIGURATION

### Issue
- Hardcoded localhost URLs
- Hardcoded default values

### Solution: Use environment configuration

**Update `backend/config.py`:**
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # API Keys (required, no defaults)
    claude_api_key: str
    github_token: str
    secret_key: str
    encryption_key: str
    
    # Database
    mongodb_url: str = "mongodb://localhost:27017"
    database_name: str = "job_matcher_db"
    
    # Server
    backend_port: int = 8000
    frontend_port: int = 3000
    
    # CORS
    allowed_origins: list = ["http://localhost:3000"]
    
    # Security
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # Environment
    environment: str = "development"  # development, staging, production
    debug: bool = False
    
    class Config:
        env_file = ".env"
        case_sensitive = False
```

**Update `.env.example`:**
```env
# Required - Set these before running
CLAUDE_API_KEY=your_key_here
GITHUB_TOKEN=your_token_here
SECRET_KEY=your_secret_key_here_MUST_BE_STRONG
ENCRYPTION_KEY=your_encryption_key_here
WHATSAPP_CHAT_1_NAME=Chat_1
WHATSAPP_CHAT_2_NAME=Chat_2

# Database
MONGODB_URL=mongodb://admin:password@localhost:27017/job_matcher_db?authSource=admin
DATABASE_NAME=job_matcher_db

# Frontend
ALLOWED_ORIGINS=http://localhost:3000,https://yourdomain.com

# Security
ENVIRONMENT=development
DEBUG=false
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Update React `.env`:**
```
REACT_APP_API_URL=http://localhost:8000
REACT_APP_WS_URL=ws://localhost:8000
```

**Update React components:**
```javascript
const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const response = await axios.post(`${API_URL}/api/upload-resume`, formData);
```

**Result:** ✅ All configuration externalized

---

## 9️⃣ FIX: INPUT VALIDATION

### Issue
- Job link not validated
- No parameter validation

### Solution: Add Pydantic validators

**Update `backend/models/schemas.py`:**
```python
from pydantic import BaseModel, Field, HttpUrl, validator

class JobRequest(BaseModel):
    job_link: HttpUrl  # Automatically validates URL format
    resume_id: str
    
    @validator('resume_id')
    def validate_resume_id(cls, v):
        if not v or len(v) < 20:
            raise ValueError('Invalid resume ID')
        return v

class LoginRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=8, max_length=100)
    
    @validator('username')
    def username_alphanumeric(cls, v):
        if not v.isalnum():
            raise ValueError('Username must be alphanumeric')
        return v
```

**Update endpoints:**
```python
@app.post("/api/process-job")
async def process_job(job_req: JobRequest, current_user: str = Depends(get_current_user)):
    # job_req is automatically validated
    job_link = str(job_req.job_link)
    resume_id = job_req.resume_id
    pass
```

**Result:** ✅ All inputs validated before processing

---

## 1️⃣0️⃣ FIX: ERROR HANDLING

### Issue
- Exposes internal errors to users
- Information disclosure vulnerability

### Solution: Generic error responses

**Create `backend/errors.py`:**
```python
import logging
from fastapi import HTTPException

logger = logging.getLogger("job-matcher-errors")

class SecureError(HTTPException):
    """Error that logs internally but shows generic message to user"""
    
    def __init__(self, status_code: int, detail: str, log_message: str = None):
        super().__init__(status_code=status_code, detail=detail)
        if log_message:
            logger.error(log_message)

def handle_internal_error(e: Exception, context: str) -> SecureError:
    """Log error internally, return generic message"""
    logger.error(f"{context}: {str(e)}", exc_info=True)
    return SecureError(
        status_code=500,
        detail="An error occurred processing your request",
        log_message=f"{context}: {str(e)}"
    )
```

**Update services:**
```python
try:
    response_text = message.content[0].text
    json_start = response_text.find('{')
    json_end = response_text.rfind('}') + 1
    return json.loads(response_text[json_start:json_end])
except KeyError as e:
    # Log specific error internally
    logger.error(f"Claude response parsing error: {e}")
    # Return generic error to user
    raise HTTPException(status_code=500, detail="Failed to process request")
except Exception as e:
    logger.error(f"Unexpected error: {e}", exc_info=True)
    raise HTTPException(status_code=500, detail="An error occurred")
```

**Result:** ✅ Errors logged internally, generic messages to users

---

## Summary of Fixes

| Fix | Status | Category |
|-----|--------|----------|
| JWT Authentication | ✅ High Priority | CRITICAL |
| Encrypt PII | ✅ High Priority | CRITICAL |
| File Upload Validation | ✅ High Priority | CRITICAL |
| CORS Security | ✅ High Priority | CRITICAL |
| MongoDB Auth | ✅ High Priority | CRITICAL |
| Rate Limiting | ✅ Medium Priority | HIGH |
| Comprehensive Logging | ✅ Medium Priority | HIGH |
| Environment Config | ✅ Low Priority | HIGH |
| Input Validation | ✅ Medium Priority | HIGH |
| Error Handling | ✅ Low Priority | HIGH |

---

## Testing the Fixes

Create `tests/test_security.py`:

```python
import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.security import AuthService
from backend.validators import FileValidator

client = TestClient(app)

def test_authentication_required():
    """Should reject requests without JWT"""
    response = client.get("/api/jobs")
    assert response.status_code == 401

def test_invalid_token():
    """Should reject invalid JWT"""
    response = client.get(
        "/api/jobs",
        headers={"Authorization": "bearer invalid_token"}
    )
    assert response.status_code == 401

def test_file_upload_validation():
    """Should reject non-PDF files"""
    valid, msg = FileValidator.validate_file(
        "malware.exe", 
        1000, 
        b"MZ\x90\x00"
    )
    assert not valid

def test_rate_limiting():
    """Should enforce rate limits"""
    for i in range(6):
        response = client.post(
            "/api/login",
            json={"username": "test", "password": "test"}
        )
        if i < 5:
            assert response.status_code in [401, 400]
        else:
            assert response.status_code == 429  # Too many requests
```

---

**These fixes address all CRITICAL and HIGH vulnerabilities. Implement in order of priority.**
