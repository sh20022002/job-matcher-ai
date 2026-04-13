# 🎯 LOCAL USE ONLY - README

**For:** Private, single-user, local machine use  
**Security:** Simplified for local development (no auth, no encryption)  
**Setup Time:** 10 minutes  

---

## 🚀 START HERE

### Windows Users:
```bash
setup-local.bat
```

### Mac/Linux Users:
```bash
chmod +x setup-local.sh
./setup-local.sh
```

Then open: **http://localhost:3000**

---

## ⏱️ WHAT HAPPENS IN 10 MINUTES

1. **Python packages** installed
2. **Node.js packages** installed
3. **MongoDB** starts (local)
4. **Backend API** starts (port 8000)
5. **Frontend** starts (port 3000)
6. **App** opens in browser

Everything runs **locally on your machine** with no setup hassle.

---

## 🎯 THE 3 CORE FEATURES

### 1️⃣ Upload Resume
- PDF to job matching
- Automatic skill extraction

### 2️⃣ Scan WhatsApp
- Find job links in your chats
- No manual copy-paste

### 3️⃣ Match & Tailor
- Claude AI analyzes fit
- Get tailored resume + cover letter

---

## 📋 REQUIREMENTS

- ✅ Python 3.8+
- ✅ Node.js 14+
- ✅ 500MB free disk space
- ✅ Claude API key (free tier works)
- ✅ Chrome browser (for WhatsApp scanning)

---

## 🔑 GET YOUR API KEY

1. Go to: **https://console.anthropic.com/api/keys**
2. Click "Create Key"
3. Copy the key (starts with `sk-ant-`)
4. Paste into `.env` file

Takes 2 minutes, it's free.

---

## 📁 PROJECT STRUCTURE

```
job-matcher-ai/
├── backend/           # Python FastAPI server
│   ├── main.py       # API endpoints
│   └── services/     # Claude, GitHub, WhatsApp
├── frontend/         # React web app
│   └── src/components/
├── data/
│   └── resumes/      # Your uploaded PDFs
├── .env              # Your API keys
└── GETTING_STARTED_LOCAL.md  # Full guide
```

---

## 🎯 TYPICAL WORKFLOW

```
1. Start application
   → setup-local.bat

2. Upload resume
   → Drag & drop PDF

3. Scan WhatsApp
   → Click button, scan QR code

4. See job matches
   → System finds links from chats

5. Process one job
   → Get tailored resume & cover letter

6. Chat with Claude
   → Ask questions about jobs
```

---

## ⚙️ WHAT'S RUNNING

| Service | Port | Purpose |
|---------|------|---------|
| Frontend | 3000 | React web app |
| Backend | 8000 | REST API |
| MongoDB | 27017 | Job & resume data |

All **local only** - not accessible from the internet.

---

## 🛑 WHAT'S DIFFERENT FROM PRODUCTION

❌ **NOT included in local version:**
- User authentication (it's just you)
- Data encryption (local machine only)
- Rate limiting (you can't DDOS yourself)
- CORS restrictions (localhost only)
- HTTPS (not needed locally)

✅ **What IS included:**
- All core AI features
- Resume parsing
- Job matching
- Chat with Claude
- GitHub integration
- WhatsApp scanning

---

## 📚 FULL DOCUMENTATION

- **GETTING_STARTED_LOCAL.md** - Detailed setup guide
- **README.md** - Project overview
- **WORKFLOW.md** - How features work
- **SECURITY_AUDIT.md** - Why security was skipped locally

---

## 🆘 COMMON ISSUES

### "Port 3000 in use"
```bash
# Kill process on port 3000
# Windows: netstat -ano | findstr :3000 → taskkill /PID <PID>
# Mac/Linux: lsof -i :3000 → kill -9 <PID>
```

### "MongoDB won't start"
```bash
# Try manual start:
docker run -p 27017:27017 mongo:latest

# Or use local MongoDB if installed
mongod
```

### "Claude API key error"
- Make sure you have `sk-ant-` prefix
- Check key is from console.anthropic.com (not old API)
- Wait 5 seconds after updating .env

### "WhatsApp scan fails"
- Make sure Chrome is installed
- Use Chrome, not Edge or Safari
- Have WhatsApp Web open and logged in

---

## 💡 TIPS & TRICKS

### Speed things up:
Edit `backend/services/whatsapp_scraper.py`:
```python
# Change: time.sleep(3) → time.sleep(0.5)
```

### Check your database:
```bash
mongo localhost:27017
use job_matcher
db.jobs.find()  # See all jobs
db.resumes.find()  # See all resumes
exit
```

### Reset everything:
```bash
# Delete all jobs & resumes:
docker stop job-matcher-mongo
docker rm job-matcher-mongo
docker run -d -p 27017:27017 --name job-matcher-mongo mongo:latest
```

### Run without Docker:
Install MongoDB locally instead of Docker:
```bash
brew install mongodb-community  # Mac
# Then use: mongod
```

---

## ✨ IT JUST WORKS

No complex security setup, no multi-database setup, no authentication headaches. 

Just:
1. Run setup
2. Add API key
3. Open http://localhost:3000
4. Start using it

That's it! 🎉

---

## 🚀 NEXT STEPS

1. **Read:** [GETTING_STARTED_LOCAL.md](GETTING_STARTED_LOCAL.md)
2. **Run:** `setup-local.bat` (Windows) or `./setup-local.sh` (Mac/Linux)
3. **Get Key:** From console.anthropic.com
4. **Use:** http://localhost:3000

---

## ⚠️ REMEMBER

**This is for LOCAL, PRIVATE use only:**
- ✅ Use on your personal laptop
- ✅ Use on home/office network
- ❌ Don't expose port 3000 to internet
- ❌ Don't share with multiple users
- ❌ Don't use with confidential data

If you need to share this or use in production, see the full security documentation.

---

**Questions?** Open [GETTING_STARTED_LOCAL.md](GETTING_STARTED_LOCAL.md) - it has all the answers!

🎯 **Ready?** Run `setup-local.bat` or `./setup-local.sh` now!
