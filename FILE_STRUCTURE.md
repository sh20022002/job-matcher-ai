## 📂 Complete Project Structure

```
job-matcher-ai/
│
├── 📋 Configuration Files
│   ├── .env.example                    # Template for environment variables
│   ├── .gitignore                      # Git ignore rules
│   ├── requirements.txt                # Python dependencies
│   ├── requirements-dev.txt            # Dev dependencies
│   ├── docker-compose.yml              # Docker orchestration
│   ├── Dockerfile                      # Backend container
│   └── Dockerfile.frontend             # Frontend container
│
├── 📚 Documentation
│   ├── README.md                       # Complete documentation
│   ├── GETTING_STARTED.md              # Quick start (5 min setup)
│   ├── PROJECT_SUMMARY.md              # Architecture overview
│   ├── WORKFLOW.md                     # Step-by-step usage
│   └── FILE_STRUCTURE.md               # This file
│
├── 🚀 Setup Scripts
│   ├── setup.bat                       # Windows setup automation
│   ├── setup.sh                        # Mac/Linux setup automation
│
├── 🐍 Backend (FastAPI - Port 8000)
│   ├── backend/
│   │   ├── __init__.py
│   │   ├── main.py                     ⭐️ FastAPI app entry point
│   │   ├── config.py                   # Settings from .env
│   │   │
│   │   ├── 🧠 Services (Business Logic)
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── claude_service.py       ⭐️ Claude AI integration
│   │   │   │   ├─ match_job_skills()
│   │   │   │   ├─ tailor_resume()
│   │   │   │   ├─ generate_cover_letter()
│   │   │   │   └─ chat_with_agent()
│   │   │   │
│   │   │   ├── pdf_extractor.py        ⭐️ Resume PDF parsing
│   │   │   │   └─ extract_from_pdf()
│   │   │   │
│   │   │   ├── github_service.py       ⭐️ GitHub API integration
│   │   │   │   ├─ fetch_user_repos()
│   │   │   │   ├─ get_top_repos()
│   │   │   │   └─ extract_learnings_and_problems()
│   │   │   │
│   │   │   ├── whatsapp_scraper.py     ⭐️ Selenium WhatsApp automation
│   │   │   │   ├─ initialize()
│   │   │   │   ├─ open_chat()
│   │   │   │   ├─ extract_messages()
│   │   │   │   ├─ extract_job_links_from_messages()
│   │   │   │   └─ scrape_two_chats()
│   │   │   │
│   │   │   ├── database.py             ⭐️ MongoDB async operations
│   │   │   │   ├─ add_job()
│   │   │   │   ├─ get_job()
│   │   │   │   ├─ list_jobs()
│   │   │   │   ├─ save_resume()
│   │   │   │   ├─ save_chat_session()
│   │   │   │   └─ add_message_to_session()
│   │   │
│   │   ├── 📦 Models (Data Structures)
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── schemas.py              ⭐️ Pydantic models
│   │   │       ├─ Resume
│   │   │       ├─ JobRecord
│   │   │       ├─ TailoredResume
│   │   │       ├─ CoverLetter
│   │   │       ├─ GitHubProject
│   │   │       ├─ ChatMessage
│   │   │       └─ ChatSession
│   │   │
│   │   ├── 🛣️  API Routes
│   │   └── api/
│   │       └── __init__.py
│   │           (Routes defined in main.py)
│   │
│   └── ✨ API Endpoints Summary
│       POST   /api/upload-resume
│       POST   /api/scrape-whatsapp
│       POST   /api/process-job
│       GET    /api/jobs
│       PUT    /api/jobs/{id}
│       GET    /api/github-projects
│       WS     /api/chat
│       GET    /api/health
│
├── ⚛️  Frontend (React - Port 3000)
│   ├── frontend/
│   │   ├── package.json                # npm dependencies
│   │   │
│   │   ├── 🌐 Public Files
│   │   ├── public/
│   │   │   └── index.html              # HTML entry point
│   │   │
│   │   ├── 💻 React Source Code
│   │   ├── src/
│   │   │   ├── index.js                ⭐️ React entry point
│   │   │   ├── index.css               # Global styles
│   │   │   │
│   │   │   ├── App.js                  ⭐️ Main app component
│   │   │   ├── App.css                 # App styling
│   │   │   │
│   │   │   ├── 🧩 Components
│   │   │   ├── components/
│   │   │   │   ├── index.js            # Component exports
│   │   │   │   │
│   │   │   │   ├── ResumeUpload.js     ⭐️ PDF upload
│   │   │   │   │   ├─ File input
│   │   │   │   │   └─ POST /api/upload-resume
│   │   │   │   │
│   │   │   │   ├── WhatsAppScraper.js  ⭐️ Chat scanning
│   │   │   │   │   ├─ Start scan button
│   │   │   │   │   └─ Display found jobs
│   │   │   │   │
│   │   │   │   ├── JobProcessor.js     ⭐️ Job processing
│   │   │   │   │   ├─ Job link input
│   │   │   │   │   ├─ Match score display
│   │   │   │   │   ├─ Tailored resume preview
│   │   │   │   │   ├─ Cover letter display
│   │   │   │   │   └─ GitHub projects with bullets
│   │   │   │   │
│   │   │   │   ├── ChatAgent.js        ⭐️ AI chat interface
│   │   │   │   │   ├─ WebSocket connection
│   │   │   │   │   ├─ Message input
│   │   │   │   │   └─ Chat history
│   │   │   │   │
│   │   │   │   └── JobsList.js         ⭐️ Job tracking
│   │   │   │       ├─ Filter by status
│   │   │   │       ├─ Status updates
│   │   │   │       └─ Application links
│   │   │   │
│   │   │   ├── 📄 Pages
│   │   │   └── pages/
│   │   │       (Component structure, pages exported)
│   │
│   └── ✨ UI Features Summary
│       • Resume upload & extraction
│       • WhatsApp chat scanning
│       • Job processing with AI
│       • Real-time chat with Claude
│       • Application tracking
│       • Job list with filters
│
├── 💾 Data Storage
│   ├── data/
│   │   ├── resumes/                    # Uploaded PDF files
│   │   └── jobs/                       # Job application records
│   │
│   └── 🗄️  MongoDB Collections
│       ├─ jobs (application records)
│       ├─ resumes (extracted resume content)
│       └─ chat_sessions (conversation history)
│
└── 🔌 External APIs
    ├── 🤖 Claude API (anthropic.com)
    │   └─ Job matching, resume tailoring, cover letters
    │
    ├── 🐙 GitHub API (github.com)
    │   └─ Fetch user repositories & projects
    │
    ├── 💬 WhatsApp Web (web.whatsapp.com)
    │   └─ Automated via Selenium WebDriver
    │
    └── 🗄️  MongoDB (local or cloud)
        └─ Store all application data
```

---

## 🔗 Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                       USER INTERFACE (React)                     │
├─────────────────────────────────────────────────────────────────┤
│  ResumeUpload  WhatsAppScraper  JobProcessor  ChatAgent JobsList │
└────────────────┬────────────────┬──────────────┬────────────────┘
                 │                │              │
         ┌───────┴────────────────┴──────────────┴─────────┐
         │                                                  │
         ↓                                                  ↓
    REST API                                         WebSocket
    (HTTP POST/GET)                                 (Bidirectional)
         │                                                  │
    ┌────┴──────────────────────────────────────────────────┴────┐
    │                                                             │
    ↓                                                             ↓
┌────────────────────────────────────────────────────────────────┐
│                  FastAPI Backend (Python)                      │
├────────────────────────────────────────────────────────────────┤
│  main.py (routes) → Services Layer:                           │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │ Services Orchestration:                                 │  │
│  │                                                          │  │
│  │ 1️⃣  Upload Resume                                       │  │
│  │    → PDFResumeExtractor (extract text)                  │  │
│  │    → Parse into JSON schema                             │  │
│  │    → Save to DB                                         │  │
│  │    → Return resume_id                                   │  │
│  │                                                          │  │
│  │ 2️⃣  Scan WhatsApp                                       │  │
│  │    → WhatsAppScraper (Selenium)                         │  │
│  │    → Open 2 chats                                       │  │
│  │    → Extract messages                                   │  │
│  │    → Find job links (regex)                             │  │
│  │    → Return job list                                    │  │
│  │                                                          │  │
│  │ 3️⃣  Process Job                                         │  │
│  │    → ClaudeService.match_job_skills()                  │  │
│  │    → ClaudeService.tailor_resume()                     │  │
│  │    → GitHubService.get_top_repos()                     │  │
│  │    → ClaudeService.generate_cover_letter()            │  │
│  │    → Database.add_job()                                │  │
│  │    → Return all materials                              │  │
│  │                                                          │  │
│  │ 4️⃣  Chat with Claude                                   │  │
│  │    → ClaudeService.chat_with_agent()                  │  │
│  │    → Database.add_message_to_session()                │  │
│  │    → Return response                                   │  │
│  │                                                          │  │
│  │ 5️⃣  Track Jobs                                         │  │
│  │    → Database.list_jobs()                              │  │
│  │    → Database.update_job()                             │  │
│  │    → Return job list                                   │  │
│  │                                                          │  │
│  └─────────────────────────────────────────────────────────┘  │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │
│  │ Claude API   │  │ GitHub API   │  │ Selenium WD  │        │
│  │ (Anthropic)  │  │ (Public)     │  │ (Browser)    │        │
│  └──────────────┘  └──────────────┘  └──────────────┘        │
│                                                                 │
└────────────────────────────────────────────────────────────────┘
                            │
                            ↓
┌────────────────────────────────────────────────────────────────┐
│                    MongoDB Database                             │
├────────────────────────────────────────────────────────────────┤
│  Collections:                                                  │
│  ├─ jobs (JobRecord documents)                               │
│  │  └─ Contains: link, title, company, match_score,         │
│  │              tailored_resume, cover_letter,               │
│  │              github_projects, status, notes               │
│  │                                                             │
│  ├─ resumes (Resume documents)                               │
│  │  └─ Contains: filename, content (JSON), created_at       │
│  │                                                             │
│  └─ chat_sessions (ChatSession documents)                    │
│     └─ Contains: user_id, messages[], current_job           │
│                                                                 │
└────────────────────────────────────────────────────────────────┘
```

---

## 🎯 Component Relationships

```
ResumeUpload
    └─→ uploads PDF file
        └─→ PDFResumeExtractor
            └─→ returns resume_id

WhatsAppScraper
    └─→ triggers scan
        └─→ WhatsAppScraper service
            └─→ returns job links

JobProcessor (depends on resume_id)
    ├─→ ClaudeService.match_job_skills()
    ├─→ ClaudeService.tailor_resume()
    ├─→ GitHubService.get_top_repos()
    ├─→ ClaudeService.generate_cover_letter()
    └─→ Database.add_job()

ChatAgent
    └─→ WebSocket to ClaudeService
        └─→ maintains conversation history

JobsList
    ├─→ Database.list_jobs()
    └─→ Database.update_job()
```

---

## 📋 File Count Summary

```
Total Files Created: ~40

Backend:
  - 1 main app file
  - 1 config file
  - 5 service files
  - 1 models/schemas file
  - Dependencies: requirements.txt

Frontend:
  - 1 main App component
  - 1 styling file
  - 5 component files
  - 1 index entry point
  - 1 CSS styling
  - Dependencies: package.json

Documentation:
  - 4 markdown files (README, GETTING_STARTED, PROJECT_SUMMARY, WORKFLOW)

Configuration:
  - Docker compose + Dockerfiles
  - Setup scripts (Windows & Unix)
  - Environment template
  - Git ignore

Data:
  - 2 directories (resumes/, jobs/)
```

---

**Navigate to GETTING_STARTED.md to begin setup in 5 minutes!**
