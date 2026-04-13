# Job Matcher AI - Project Summary

## 🎯 What Was Built

A complete **AI-powered job matching and application system** that:

1. **Scans WhatsApp chats** for job opportunities
2. **Tailors your resume** to each job using Claude AI
3. **Generates cover letters** with your GitHub projects
4. **Tracks applications** with match scores and changes
5. **Provides a chat interface** to discuss jobs with Claude

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│             React Frontend (Port 3000)                   │
│  - Upload Resume UI                                      │
│  - WhatsApp Scanner                                      │
│  - Job Processor                                         │
│  - Chat Agent Interface                                  │
│  - Job Tracking Dashboard                                │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ REST API + WebSocket
                     ↓
┌─────────────────────────────────────────────────────────┐
│        FastAPI Backend (Port 8000)                       │
├─────────────────────────────────────────────────────────┤
│ Services:                                                │
│  • Claude Service (AI matching & tailoring)             │
│  • PDF Extractor (resume parsing)                       │
│  • WhatsApp Scraper (Selenium automation)               │
│  • GitHub Service (project fetching)                    │
│  • Database Service (MongoDB operations)                │
└────────────────┬──────────────────┬─────────────────────┘
                 │                  │
    ┌────────────┘                  └─────────────┐
    ↓                                             ↓
┌──────────────────────────────────┐  ┌─────────────────┐
│      MongoDB (Port 27017)        │  │  Claude API     │
│  - Jobs collection               │  │  + GitHub API   │
│  - Resumes collection            │  │  + Selenium WD  │
│  - Chat sessions collection      │  └─────────────────┘
└──────────────────────────────────┘
```

---

## 📁 Project Structure

```
job-matcher-ai/
│
├── backend/                          # Python FastAPI backend
│   ├── config.py                     # Environment configuration
│   ├── main.py                       # FastAPI application (PORT 8000)
│   ├── models/
│   │   └── schemas.py                # Pydantic models
│   ├── services/
│   │   ├── claude_service.py         # AI job matching & tailoring
│   │   ├── pdf_extractor.py          # Resume parsing (PyPDF2)
│   │   ├── github_service.py         # GitHub API integration
│   │   ├── whatsapp_scraper.py       # WhatsApp Web scraping (Selenium)
│   │   └── database.py               # MongoDB async operations
│   └── api/
│
├── frontend/                         # React application
│   ├── package.json
│   ├── public/
│   │   └── index.html
│   └── src/
│       ├── App.js                    # Main component
│       ├── App.css                   # Styling
│       ├── index.js
│       ├── index.css
│       └── components/
│           ├── ResumeUpload.js       # PDF upload component
│           ├── WhatsAppScraper.js    # Chat scanning component
│           ├── JobProcessor.js       # Job processing component
│           ├── ChatAgent.js          # WebSocket chat component
│           ├── JobsList.js           # Job tracking component
│           └── index.js              # Component exports
│
├── data/
│   ├── resumes/                      # Uploaded PDF files
│   └── jobs/                         # Job records
│
├── Requirements & Config
│   ├── requirements.txt               # Python dependencies
│   ├── requirements-dev.txt           # Dev dependencies
│   ├── .env.example                   # Environment template
│   ├── docker-compose.yml             # Docker orchestration
│   ├── Dockerfile                     # Backend container
│   └── Dockerfile.frontend            # Frontend container
│
├── Setup Scripts
│   ├── setup.bat                      # Windows setup
│   ├── setup.sh                       # Mac/Linux setup
│
└── Documentation
    ├── README.md                      # Full documentation
    ├── GETTING_STARTED.md             # Quick start guide
    └── PROJECT_SUMMARY.md             # This file
```

---

## 🔄 Data Flow

### Resume Processing Flow
```
User uploads PDF
     ↓
PDFResumeExtractor.extract_from_pdf()
     ↓
Parse text → Extract skills, experience, contact
     ↓
Save to MongoDB (resumes collection)
     ↓
Frontend receives resume_id
```

### Job Matching Flow
```
User provides job link
     ↓
Claude matches skills (match_job_skills())
     ↓
Calculate match score (0-100)
     ↓
Identify matched & missing skills
     ↓
Tailor resume content
     ↓
Generate cover letter with GitHub projects
     ↓
Save job record with all details
     ↓
Frontend displays results
```

### WhatsApp Scanning Flow
```
Click "Scan WhatsApp"
     ↓
WhatsAppScraper.initialize() → Wait for QR code
     ↓
Open chat 1 → Extract messages → Find job links
     ↓
Open chat 2 → Extract messages → Find job links
     ↓
Return collected job links + context
     ↓
Frontend displays links for processing
```

---

## 🔑 Key Components

### Backend Services

#### 1. **ClaudeService** (`claude_service.py`)
- `match_job_skills()` - Score resume against job
- `tailor_resume()` - Customize resume for job
- `generate_cover_letter()` - Create job-specific letter
- `chat_with_agent()` - Conversational AI

#### 2. **PDFResumeExtractor** (`pdf_extractor.py`)
- Extract text from PDF
- Parse into structured JSON:
  - Name, contact info
  - Skills (keyword detection)
  - Experience, education
  - Maintains raw text

#### 3. **GitHubService** (`github_service.py`)
- Fetch user's public repositories
- Get top 3 repos by stars
- Extract learnings & problems solved
- Include repo descriptions

#### 4. **WhatsAppScraper** (`whatsapp_scraper.py`)
- Selenium WebDriver automation
- Scan 2 specific chat names
- Extract messages
- Find job links (LinkedIn, Indeed, Glassdoor, etc.)
- Return context around links

#### 5. **Database** (`database.py`)
- MongoDB async operations
- Collections: jobs, resumes, chat_sessions
- Indexes for performance
- CRUD operations

### Frontend Components

#### 1. **ResumeUpload**
- File input for PDF
- Uploads to `/api/upload-resume`
- Returns resume_id for processing

#### 2. **WhatsAppScraper**
- Triggers `/api/scrape-whatsapp`
- Displays found job links
- Shows source chat info

#### 3. **JobProcessor**
- Takes job link + resume_id
- Sends to `/api/process-job`
- Displays:
  - Match score
  - Matched skills
  - Resume changes
  - Generated cover letter
  - GitHub projects with bullet points

#### 4. **ChatAgent**
- WebSocket connection to `/api/chat`
- Conversational interface
- Real-time Claude responses

#### 5. **JobsList**
- Lists all processed jobs
- Filter by status
- Update application status
- Track progress

---

## 🌐 API Endpoints

### Resume Management
```bash
POST /api/upload-resume
  Input: PDF file
  Output: { resume_id, filename, extracted_content }

GET /api/resume/{id}
  Output: Resume document
```

### Job Processing
```bash
POST /api/scrape-whatsapp
  Output: { jobs_found, jobs: [{ link, source_chat, context }] }

POST /api/process-job
  Input: { job_link, resume_id }
  Output: {
    match_score,
    matched_skills,
    tailored_resume: { content, changes },
    cover_letter: { text, key_points },
    github_projects: [{ repo, learnings, problems }]
  }
```

### Job Tracking
```bash
GET /api/jobs[?status=pending|matched|applied|rejected]
  Output: { jobs: [{ id, title, company, status, ... }] }

PUT /api/jobs/{id}
  Input: { status, notes }
  Output: { success: true }
```

### GitHub
```bash
GET /api/github-projects
  Output: { 
    projects: [{
      repo_name,
      url,
      learnings: [...],
      problems_solved: [...]
    }]
  }
```

### Chat
```bash
WS /api/chat
  Send: { message: "user input" }
  Receive: { role: "assistant", content: "response" }
```

---

## 🗄️ MongoDB Schema

### jobs collection
```javascript
{
  _id: ObjectId,
  job_link: "https://...",
  job_title: "Software Engineer",
  company: "Acme Corp",
  description: "...",
  required_skills: ["Python", "React"],
  status: "pending" | "matched" | "applied" | "rejected",
  match_score: 85,
  tailored_resume: {
    content: {...},
    changes_made: ["Updated summary", "Highlighted React skills"]
  },
  cover_letter: {
    content: "...",
    key_points: ["5 years experience", "Built 3 of mentioned projects"]
  },
  github_projects: [{
    repo_name: "project-name",
    url: "https://github.com/...",
    learnings: ["..."],
    problems_solved: ["..."]
  }],
  application_link: "https://apply.com/...",
  notes: "Keep in touch with recruiter",
  discovered_at: ISODate(),
  created_at: ISODate()
}
```

### resumes collection
```javascript
{
  _id: ObjectId,
  filename: "my-resume.pdf",
  content: {
    name: "John Doe",
    contact: {
      email: "john@example.com",
      phone: "+1 555-123-4567"
    },
    summary: "...",
    skills: ["Python", "JavaScript", "React"],
    experience: [{...}],
    education: [{...}],
    raw_text: "full pdf text..."
  },
  created_at: ISODate(),
  updated_at: ISODate()
}
```

### chat_sessions collection
```javascript
{
  _id: ObjectId,
  user_id: "user_default",
  messages: [{
    role: "user" | "assistant",
    content: "...",
    timestamp: ISODate()
  }],
  current_job: "job_id_if_discussing",
  created_at: ISODate()
}
```

---

## 🚀 Getting Started (Quick Reference)

### 1. Install & Configure
```bash
# Run setup for your OS
setup.bat          # Windows
./setup.sh         # Mac/Linux

# Edit .env with your keys
CLAUDE_API_KEY=...
GITHUB_TOKEN=...
WHATSAPP_CHAT_1_NAME=...
WHATSAPP_CHAT_2_NAME=...
```

### 2. Start Services
```bash
# Terminal 1: MongoDB
docker run -p 27017:27017 mongo:latest

# Terminal 2: Backend
python backend/main.py

# Terminal 3: Frontend
cd frontend && npm start
```

### 3. Use the App
- Visit http://localhost:3000
- Upload PDF resume
- Scan WhatsApp (login to web.whatsapp.com first)
- Process jobs & get tailored materials
- Track applications

---

## 💾 Storage

- **Uploaded Resumes**: `data/resumes/` (copies of PDFs)
- **Database**: MongoDB (records, tracked jobs, chat history)
- **Sessions**: In-memory + MongoDB

---

## 🔐 Security Considerations

⚠️ **Important:**
- `.env` is NOT committed to git (use .env.example)
- Never share API keys publicly
- WhatsApp session is local & temporary
- Consider using secret managers in production
- API keys should be rotated regularly

---

## 🎓 What This Project Demonstrates

✅ **Full-stack development** (Python + React)  
✅ **AI integration** (Claude API)  
✅ **Database design** (MongoDB schema)  
✅ **Web automation** (Selenium)  
✅ **REST API design** (FastAPI)  
✅ **Real-time communication** (WebSockets)  
✅ **File processing** (PDF extraction)  
✅ **Async programming** (Python async/await)  
✅ **Frontend state management** (React hooks)  
✅ **Docker containerization**  

---

## 📈 Next Enhancements

- [ ] Job market salary insights
- [ ] Interview prep materials
- [ ] LinkedIn job import
- [ ] Resume strength scoring
- [ ] Mobile app version
- [ ] Email integration (auto-apply)
- [ ] Job alerts (Slack/Discord)
- [ ] Multi-language support
- [ ] User authentication

---

## 📞 Support

**Check these files for help:**
- `README.md` - Complete documentation
- `GETTING_STARTED.md` - Quick start guide
- Backend logs: `python backend/main.py` output
- Frontend logs: Browser DevTools Console
- MongoDB: Use MongoDB Compass to inspect data

---

**Built with Claude AI, FastAPI, React, and MongoDB**  
*Project created for intelligent job application automation*
