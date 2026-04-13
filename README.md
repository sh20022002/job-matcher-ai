# 🤖 Job Matcher AI

An intelligent job matching system that scans WhatsApp chats for job opportunities, tailors your resume using Claude AI, and generates customized cover letters with your GitHub projects.

## Features

✅ **WhatsApp Chat Scraping** - Automatically scan 2 WhatsApp chats for job links  
✅ **Resume Extraction** - Upload PDF resume and extract structured data  
✅ **Intelligent Job Matching** - Match resume skills with job requirements using Claude  
✅ **Resume Tailoring** - Automatically customize resume for each job  
✅ **Cover Letter Generation** - Generate job-specific cover letters mentioning your GitHub projects  
✅ **GitHub Integration** - Automatically fetch your 3 top GitHub projects with learnings  
✅ **Job Tracking** - Keep records of all jobs with tailored resumes and application links  
✅ **Chat Agent** - Converse with Claude AI about your job search  

## Tech Stack

**Backend:**
- FastAPI
- Python 3.8+
- MongoDB
- Selenium (WhatsApp Web automation)
- Anthropic Claude API
- PyPDF2 (Resume extraction)

**Frontend:**
- React 18
- Axios (HTTP client)
- WebSocket (Real-time chat)

## Project Structure

```
job-matcher-ai/
├── backend/
│   ├── api/              # API routes
│   ├── models/           # Pydantic schemas
│   ├── services/         # Business logic
│   │   ├── claude_service.py      # Claude AI integration
│   │   ├── pdf_extractor.py       # Resume parsing
│   │   ├── github_service.py      # GitHub API
│   │   ├── whatsapp_scraper.py    # WhatsApp automation
│   │   └── database.py            # MongoDB operations
│   ├── config.py         # Configuration
│   └── main.py           # FastAPI app
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── App.js
│   │   └── index.js
│   └── package.json
├── data/
│   ├── resumes/          # Uploaded PDFs
│   └── jobs/             # Job records
├── requirements.txt
└── .env.example
```

## Setup Instructions

### 1. Prerequisites

- Python 3.8+
- Node.js 14+
- MongoDB running locally or in cloud
- Chrome/Chromium browser (for WhatsApp)
- Claude API key

### 2. Get Claude API Key

1. Go to https://console.anthropic.com/login
2. Sign up/log in
3. Go to API Keys section
4. Create a new key
5. Copy and save securely

### 3. Get GitHub Token

1. Go to https://github.com/settings/tokens
2. Click "Generate new token"
3. Select `public_repo` scope
4. Copy and save

### 4. Backend Setup

```bash
# Navigate to project directory
cd job-matcher-ai

# Create Python virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env with your credentials
# CLAUDE_API_KEY=your_key_here
# GITHUB_TOKEN=your_token_here
# GITHUB_USERNAME=your_username
# WHATSAPP_CHAT_1_NAME=Your Chat One
# WHATSAPP_CHAT_2_NAME=Your Chat Two
# MONGODB_URL=mongodb://localhost:27017
```

### 5. Start MongoDB

```bash
# Using Docker (recommended)
docker run -d -p 27017:27017 --name mongodb mongo:latest

# Or if installed locally
mongod
```

### 6. Start Backend

```bash
cd backend
python main.py
# Server runs on http://localhost:8000
```

### 7. Frontend Setup

```bash
cd frontend
npm install
npm start
# App opens at http://localhost:3000
```

## Usage

### 1. Upload Your Resume
- Click "Upload Resume" button
- Select your PDF resume
- System extracts skills and experience

### 2. Scan WhatsApp Chats
- Click "Start WhatsApp Scan"
- **Important**: You must have WhatsApp Web open in your browser
- Scan QR code if not already logged in
- System will automatically:
  - Search for your 2 configured chat names
  - Extract all messages
  - Find job links (LinkedIn, Indeed, Glassdoor, etc.)

### 3. Process Jobs
- Copy a job link from the scan results
- Paste it in "Job Link" field
- Click "Process & Tailor Resume"
- System will:
  - Extract job description from link
  - Match your skills against requirements
  - Tailor resume to highlight matched skills
  - Generate customized cover letter
  - Include your GitHub projects with bullet points

### 4. Track Applications
- View all processed jobs in "My Jobs" tab
- Update status (Pending/Matched/Applied/Rejected)
- The system maintains history of each application

### 5. Chat with Agent
- Click "Chat Agent" tab
- Ask questions about:
  - Job matches ("Which job matches my React skills best?")
  - Resume improvements ("What should I add to my resume?")
  - Application strategy ("How to improve my match score?")

## API Endpoints

```
POST   /api/upload-resume           Upload PDF resume
POST   /api/scrape-whatsapp         Scan 2 WhatsApp chats
POST   /api/process-job             Tailor resume & generate cover letter
GET    /api/jobs                    List all job records
PUT    /api/jobs/{id}               Update job status
GET    /api/github-projects         Get your GitHub projects
WS     /api/chat                    WebSocket chat with Claude
GET    /api/health                  Health check
```

## Configuration

### WhatsApp Chat Names
Update in `.env`:
```
WHATSAPP_CHAT_1_NAME=Your First Group or Person
WHATSAPP_CHAT_2_NAME=Your Second Group or Person
```

Must match EXACTLY as shown in WhatsApp Web.

### MongoDB
```
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=job_matcher_db
```

### Claude Model
Default: `claude-3-5-sonnet-20241022` (Latest)

## Database Schema

### Jobs Collection
```json
{
  "_id": ObjectId,
  "job_link": "https://...",
  "job_title": "Software Engineer",
  "company": "Company Name",
  "description": "...",
  "required_skills": ["Python", "React"],
  "status": "pending|matched|applied|rejected",
  "match_score": 85,
  "tailored_resume": {...},
  "cover_letter": {...},
  "github_projects": [...],
  "application_link": "https://...",
  "discovered_at": ISODate(),
  "notes": ""
}
```

### Resumes Collection
```json
{
  "_id": ObjectId,
  "filename": "resume.pdf",
  "content": {
    "name": "...",
    "skills": ["Python", "React"],
    "experience": [...],
    "education": [...]
  },
  "created_at": ISODate()
}
```

## Troubleshooting

### WhatsApp Scan Not Finding Chats
- Make sure WhatsApp Web (web.whatsapp.com) is logged in
- Chat names in `.env` must match EXACTLY as shown in WhatsApp
- Wait for the 30-second QR scan timeout before proceeding
- Check browser console for error messages

### Resume Extraction Issues
- PDF must be text-based (not scanned image)
- Try converting with tools like CloudConvert
- Check that resume file is under 10MB

### MongoDB Connection Error
```bash
# Check if MongoDB is running
# Windows: Services > MongoDB
# Mac: brew services list
# Docker: docker ps (check for mongo container)
```

### Claude API Errors
- Verify API key is correct in `.env`
- Check remaining credits: https://console.anthropic.com
- Ensure internet connection is stable

## Performance Tips

1. **First-time Setup**: Initial scrapers take time to load
2. **Resume Processing**: Large resumes (5+ pages) take longer
3. **Chat Responses**: Claude responses cached when possible
4. **Database Indexing**: MongoDB automatically indexes frequently queried fields

## Security Notes

- ⚠️ Never commit `.env` file to git
- ⚠️ Store API keys securely (use secret manager in production)
- ⚠️ Don't share your GitHub token publicly
- ⚠️ WhatsApp session is local to your browser
- Consider using environment variables or secret managers

## Future Enhancements

- 🔄 Job market trends analysis
- 📊 Resume strength score
- 🎯 Salary negotiation tips
- 🔔 Job alerts for new matches
- 📱 Mobile app version
- 🌐 Multiple language support
- 🤝 LinkedIn job import
- 📈 Interview preparation

## Contributing

Feel free to fork and submit pull requests!

## License

MIT License - feel free to use this project!

## Support

Having issues? Check:
1. `.env` file is properly configured
2. All services are running (MongoDB, Backend, Frontend)
3. Browser console for error messages
4. Terminal logs for detailed error info

---

**Built with ❤️ using Claude AI & FastAPI**
