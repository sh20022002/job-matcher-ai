# 🚀 LOCAL SETUP GUIDE - Job Matcher AI

**For:** Single-user local development  
**Security:** Local-only (not for production or sharing)  
**Time to Setup:** 10 minutes

---

## ⚡ QUICKSTART (Windows)

### 1. One-Time Setup
```bash
setup.bat
```

That's it! This will:
- Install Python dependencies
- Install Node.js dependencies  
- Start MongoDB (Docker)
- Start Backend (port 8000)
- Start Frontend (port 3000)

### 2. Open Application
Go to: **http://localhost:3000**

### 3. Done!
Start scanning WhatsApp and processing jobs.

---

## 🐧 QUICKSTART (Mac/Linux)

```bash
chmod +x setup.sh
./setup.sh
```

---

## 📋 WHAT YOU NEED

### BEFORE Starting:
- ✅ Python 3.8+ installed
- ✅ Node.js 14+ installed
- ✅ Chrome browser (for WhatsApp automation)
- ✅ Docker Desktop (for MongoDB) OR local MongoDB

### API KEY:
- Get from: https://console.anthropic.com
- Add to `.env` file (see below)

---

## 🔧 MANUAL SETUP (If setup.bat doesn't work)

### Step 1: Create `.env` file

Copy from `.env.example`:
```bash
copy .env.example .env
```

Then edit `.env` and add your:
```
CLAUDE_API_KEY=sk-ant-xxxxxxxxxxxxx
GITHUB_USERNAME=your-github-username
GITHUB_TOKEN=ghp_xxxxxxxxxxxxx (optional)
```

### Step 2: Start MongoDB

**Option A: Docker (Recommended)**
```bash
docker run -d -p 27017:27017 --name mongo mongo:latest
```

**Option B: Local MongoDB**
```bash
mongod
```

### Step 3: Start Backend
```bash
cd backend
pip install -r requirements.txt
python main.py
```

Backend runs on: **http://localhost:8000**

### Step 4: Start Frontend
```bash
cd frontend
npm install
npm start
```

Frontend runs on: **http://localhost:3000**

---

## 📱 HOW TO USE

### 1. Upload Resume
- Click "Upload Resume"
- Choose your PDF resume

### 2. Scan WhatsApp
- Click "Scan WhatsApp"
- Scan QR code on your phone
- System finds job links from your chats

### 3. Process Jobs
- Paste a job link
- System analyzes match with your resume
- Get tailored resume + cover letter

### 4. Chat with Claude
- Ask questions about jobs
- Get advice on applications
- Discuss your career

---

## 🗂️ FILE LOCATIONS

| What | Where |
|------|-------|
| Your resumes | `data/resumes/` |
| Job data | MongoDB (local) |
| Config | `.env` file |
| API | `http://localhost:8000` |
| App | `http://localhost:3000` |

---

## 🆘 TROUBLESHOOTING

### "Port 8000 already in use"
```bash
# Kill process on port 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -i :8000
kill -9 <PID>
```

### "MongoDB connection failed"
```bash
# Check if running:
# Windows:
netstat -ano | findstr :27017

# Mac/Linux:
lsof -i :27017

# Or restart with docker:
docker stop mongo
docker rm mongo
docker run -d -p 27017:27017 --name mongo mongo:latest
```

### "Chrome not found for WhatsApp"
Make sure Chrome/Chromium is installed:
- Windows: Should auto-detect
- Mac: `/Applications/Google Chrome.app`
- Linux: `chromium-browser` or `google-chrome`

### "Claude API key invalid"
- Get key from: https://console.anthropic.com
- Key starts with: `sk-ant-`
- Add to `.env` file
- Restart backend

### "Resume upload fails"
- Make sure `data/resumes/` folder exists
- File must be PDF
- File size < 100MB
- Try uploading again

---

## 📊 WHAT WORKS LOCALLY

✅ Resume upload and parsing  
✅ WhatsApp chat scanning  
✅ Job link extraction  
✅ Claude AI job matching  
✅ Resume tailoring  
✅ Cover letter generation  
✅ Chat with Claude  
✅ Job tracking  
✅ GitHub project fetching  

---

## ⚠️ LOCAL-ONLY NOTES

This is configured for **local development only**:
- ✅ No authentication (single user)
- ✅ No encryption (local machine)
- ✅ No rate limiting (you only)
- ✅ Simplified setup (quick start)
- ✅ Browser auto-refresh (development)

**DO NOT:**
- ❌ Expose port 3000/8000 to internet
- ❌ Share this deployment
- ❌ Use with multiple users
- ❌ Put sensitive data on public server

---

## 🚀 ADVANCED: CUSTOM PORT

If port 8000 or 3000 used:

### Backend (different port):
```bash
# Edit backend/main.py
if __name__ == "__main__":
    uvicorn.run("main:app", host="localhost", port=9000)
```

### Frontend (different port):
```bash
# Edit frontend/package.json
"scripts": {
  "start": "PORT=3001 react-scripts start"
}
```

Then update frontend components to use new URL:
```javascript
const API_URL = "http://localhost:9000"
```

---

## 📚 DOCUMENTATION

- **README.md** - Project overview
- **GETTING_STARTED.md** - Original full setup
- **SECURITY_AUDIT.md** - What's NOT secure (for reference)
- **Main workflow** - See app while it runs

---

## 🎯 NEXT STEPS

1. Run `setup.bat` (or `setup.sh`)
2. Go to http://localhost:3000
3. Upload a resume
4. Scan WhatsApp
5. Process jobs
6. Enjoy! 🎉

---

## 💡 TIPS FOR LOCAL USE

**Speed up WhatsApp scanning:**
```python
# Edit backend/services/whatsapp_scraper.py
# Change: time.sleep(3) → time.sleep(0.5)  # Faster but less reliable
```

**Store more jobs:**
```python
# Edit backend/main.py
# Increase in-memory cache size or MongoDB limits
```

**Disable error popups:**
```javascript
// Edit frontend/src/components/ChatAgent.js
// Remove alert() and console.error() calls
```

---

## 🔍 VERIFY SETUP WORKED

```bash
# Check backend:
curl http://localhost:8000/health
# Should return: {"status": "healthy"}

# Check frontend:
curl http://localhost:3000
# Should return HTML page

# Check MongoDB:
mongo localhost:27017
# Should connect
```

---

## 🛑 TO STOP Everything

```bash
# Press Ctrl+C in each terminal:
# - Backend terminal
# - Frontend terminal

# Stop MongoDB (if Docker):
docker stop mongo

# Or kill processes:
# Windows: taskkill /IM node.exe /F
# Mac/Linux: killall node python
```

---

## 📝 COMMON TASKS

### Clear all job data:
```bash
# Delete local MongoDB:
docker stop mongo && docker rm mongo
docker run -d -p 27017:27017 --name mongo mongo:latest
```

### Reset to fresh state:
```bash
# Delete resumes:
rm -r data/resumes/*

# Restart all services:
# Kill and restart backend/frontend
```

### Check what's in your database:
```bash
# Open MongoDB shell:
mongo localhost:27017

# List jobs:
use job_matcher
db.jobs.find()

# List resumes:
db.resumes.find()

# Exit:
exit
```

---

**Questions?** Most things just work - give it a try! 🚀

Last updated: April 13, 2026
