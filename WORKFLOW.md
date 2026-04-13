# Job Matcher AI - Integration & Workflow Guide

## 🎯 Complete Workflow Example

### Scenario: You receive job links in WhatsApp and want tailored materials

#### Step 1: Initialize
```bash
# Run setup once
setup.bat  # Windows

# Start services (3 terminals)
# T1: docker run -p 27017:27017 mongo:latest
# T2: python backend/main.py  
# T3: cd frontend && npm start
```

#### Step 2: Prepare Credentials
1. Get Claude API key: https://console.anthropic.com/api-keys
2. Get GitHub token: https://github.com/settings/tokens
3. Edit `.env` with:
   - Your API keys
   - Your GitHub username
   - Your WhatsApp chat names (must match exactly)

#### Step 3: Upload Resume
```
Frontend Flow:
1. Click "Upload Resume" button
2. Select your PDF resume file
3. Click "Upload PDF Resume"
→ Backend extracts: name, email, phone, skills, experience
→ Saves to MongoDB & returns resume_id
```

#### Step 4: Scan WhatsApp Chats
```
Requirements:
- WhatsApp Web (web.whatsapp.com) must be logged in
- Chat names in .env MUST match your WhatsApp chats exactly

Frontend Flow:
1. Click "Start WhatsApp Scan"
2. Wait for Selenium to:
   a. Take control of browser
   b. Search for Chat 1 name
   c. Extract messages
   d. Search for Chat 2 name
   e. Extract messages
3. System finds all job links (LinkedIn, Indeed, Glassdoor, etc.)
→ Returns: [{ link, source_chat, context }]
```

#### Step 5: Process Each Job
```
Frontend Flow:
1. Copy a job link from scan results
2. Paste in "Job Link" field
3. Click "Process & Tailor Resume"

Backend Processing:
1. Extracts job details from link
2. Calls Claude to:
   a. Match your skills ← Returns match_score (0-100)
   b. Tailor resume ← Highlights relevant skills, reorders content
   c. Generate cover letter ← Mentions specific GitHub projects
3. Fetches your 3 top GitHub projects with:
   - Project description
   - What you learned (extracted from repo)
   - Problems it solved
4. Saves to MongoDB

Frontend Results Display:
- Match Score: XX%
- Matched Skills: [Python, React, ...]
- Resume Changes: What was modified
- Generated Cover Letter: Full cover letter text
- Key Points: Main arguments used
- Your GitHub Projects:
  - Project Name
  - What You Learned (bullet points)
  - Problems Solved (bullet points)
```

#### Step 6: Track Applications
```
Frontend Flow:
1. Go to "My Jobs" tab
2. View all processed jobs
3. For each job:
   - Update status: Pending → Matched → Applied → Rejected
   - Add notes
   - View tailored resume
   - View cover letter
   - See match score

Database tracks:
- Job link
- Company & title
- Match score
- What changed in resume
- Generated cover letter
- Your GitHub projects included
- Application status & date
```

#### Step 7: Chat with Claude About Jobs
```
Frontend Flow:
1. Click "Chat Agent" tab
2. Ask questions like:
   - "Which job matches my skills best?"
   - "How can I improve my resume for React jobs?"
   - "What should I mention about my projects?"
   
Backend Processing:
- Sends conversation to Claude
- Maintains chat history in MongoDB
- Claude has context about job matching

Claude can help with:
- Job selection advice
- Skill gap identification
- Resume improvement tips
- Application strategy
```

---

## 🔄 How Services Work Together

### Resume Upload Flow
```
User uploads PDF
    ↓
PDFResumeExtractor (PyPDF2)
    ├─ Extract text from PDF
    ├─ Parse sections (experience, education)
    ├─ Find skills (keyword matching)
    └─ Extract contact (regex for email/phone)
    ↓
Store in MongoDB: resumes collection
    ↓
Return: resume_id (used for all job processing)
```

### Job Matching Flow
```
User provides job link
    ↓
Claude Service: match_job_skills()
    ├─ Send resume content to Claude
    ├─ Send job description to Claude
    ├─ Claude analyzes & returns:
    │   ├─ match_score (0-100)
    │   ├─ matched_skills (your skills found in job)
    │   └─ missing_skills (job requires but you lack)
    ↓
Claude Service: tailor_resume()
    ├─ Takes original resume + job description
    ├─ Reorders content to prioritize job skills
    ├─ Updates summary for specific role
    └─ Returns: tailored content + list of changes
    ↓
GitHub Service: get_top_repos()
    ├─ Fetch your 3 most starred repos
    ├─ Extract learnings from descriptions
    └─ Identify problems solved
    ↓
Claude Service: generate_cover_letter()
    ├─ Reference your GitHub projects
    ├─ Mention matched skills
    ├─ Tailor to company & role
    └─ Include key points for interview
    ↓
Store in MongoDB: jobs collection
    ↓
Return all materials to frontend
```

### WhatsApp Scanning Flow
```
User clicks "Start Scan"
    ↓
WhatsAppScraper initializes
    ├─ Opens Selenium WebDriver
    ├─ Navigates to web.whatsapp.com
    └─ Waits for QR code scan (30 seconds)
    ↓
For Chat 1 (name from .env):
    ├─ Search for chat by name in search box
    ├─ Click chat from results
    ├─ Extract all message elements
    ├─ Clean and store messages
    └─ Search for job links (regex patterns)
    ↓
For Chat 2 (name from .env):
    ├─ Repeat process above
    └─ Combine results
    ↓
Return to frontend:
[
  {
    link: "https://linkedin.com/jobs/...",
    source_chat: "Job Opportunities",
    context: "Message snippet where link was found"
  },
  ...
]
```

---

## 📊 Data Model Relationships

```
┌─────────────────────────────────────────────┐
│          Resumes Collection                  │
│  { _id, filename, content, created_at }    │
└──────────────────────┬──────────────────────┘
                       │ references
                       ↓
┌─────────────────────────────────────────────┐
│           Jobs Collection                    │
│ {                                           │
│   _id,                                      │
│   job_link,                                 │
│   job_title,                                │
│   company,                                  │
│   match_score,                              │
│   tailored_resume: {                        │
│     content: {...from original resume}      │
│     changes_made: ["..."]                   │
│   },                                        │
│   cover_letter: {                           │
│     content: "...",                         │
│     key_points: ["..."]                     │
│   },                                        │
│   github_projects: [                        │
│     {                                       │
│       repo_name,                            │
│       learnings: ["..."],                   │
│       problems_solved: ["..."]              │
│     }                                       │
│   ],                                        │
│   status,                                   │
│   created_at                                │
│ }                                           │
└─────────────────────────────────────────────┘

Chat sessions: { _id, messages[], current_job }
```

---

## 🔧 Troubleshooting Workflows

### Issue: "WhatsApp chats not found"
```
Checklist:
1. ✓ web.whatsapp.com is open in browser
2. ✓ Logged in & can see your chats
3. ✓ Chat names in .env match EXACTLY (case-sensitive!)
   Example: If you see "Job Opportunities (68)"
   Then .env should have: WHATSAPP_CHAT_1_NAME=Job Opportunities
4. ✓ Wait full 30 seconds for Selenium to load
5. ✓ Try refreshing WhatsApp Web before scan

If still fails:
- Check browser console for errors (F12)
- Verify Chrome is fully loaded
- Try again after 2FA if prompted
```

### Issue: "Claude API key invalid"
```
Solution:
1. Go to https://console.anthropic.com/login
2. Verify account has credits
3. Regenerate API key if unsure
4. Update .env with new key
5. Restart backend: python backend/main.py

Common causes:
- Typo in key
- Using old/revoked key
- Account quota exceeded
```

### Issue: "Resume not extracted properly"
```
Check:
1. PDF is text-based (not scanned image)
   - Open PDF, can you select & copy text?
   - If no: convert using CloudConvert
2. File size under 10MB
3. No special encoding issues

Workaround:
- Try different PDF export format
- Use "Save as PDF" from Google Docs
- Copy text to create new PDF
```

### Issue: "MongoDB connection error"
```
Verify:
1. MongoDB running: docker ps | grep mongo
2. Port 27017 accessible: telnet localhost 27017
3. .env has correct URL: mongodb://localhost:27017

Fix:
# Start MongoDB if not running
docker run -d -p 27017:27017 --name job-matcher-mongo mongo:latest

# Restart backend
python backend/main.py
```

---

## 💡 Pro Tips

### Optimizing Job Matching
1. **Complete resume** → Better matching
2. **Include projects** → Helps GitHub service
3. **Clear job links** → Easier extraction
4. **WhatsApp clean** → Only 2 chats with jobs

### Better Cover Letters
- Mention specific projects in your resume
- Use clear GitHub descriptions
- Include learnings & achievements
- Claude will weave these into letter

### Tracking Applications
- Update status after each application
- Add notes on recruiter/timeline
- Use "rejected" to learn from mismatches

### Using Chat Agent
- Ask "why was match score only 60%?"
- Request "resume tips for senior roles"
- Discuss "how to highlight this project"

---

## 📈 Metrics to Track

As you use the system, the database tracks:

```
Job Application Metrics:
- Total jobs processed
- Average match score
- Completion rate (matched → applied)
- Success rate (applied → interview)

Resume Changes:
- Most common modifications
- Skills highlighted most frequently
- Sections that change per job

Chat Interactions:
- Questions asked
- Topics discussed
- Advice effectiveness
```

Monitor in MongoDB Compass or CLI:
```bash
# Count processed jobs
db.jobs.countDocuments()

# Average match score
db.jobs.aggregate([
  { $match: { status: "applied" } },
  { $group: { _id: null, avg: { $avg: "$match_score" } } }
])

# Jobs by status
db.jobs.countDocuments({ status: "applied" })
```

---

## 🎓 Learning Outcomes

Using this system teaches you:
- ✅ AI integration & prompt engineering
- ✅ Full-stack web development
- ✅ Database design & queries
- ✅ Web automation (Selenium)
- ✅ API design (REST + WebSocket)
- ✅ Real-time communication
- ✅ File processing
- ✅ Async programming

---

**Start with GETTING_STARTED.md, then follow this workflow!**
