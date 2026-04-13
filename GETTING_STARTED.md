# Job Matcher AI - Getting Started

## Quick Start (5 minutes)

### Step 1: Run Setup Script

**Windows:**
```bash
setup.bat
```

**Mac/Linux:**
```bash
chmod +x setup.sh
./setup.sh
```

### Step 2: Get Your API Keys

1. **Claude API Key**
   - Go to https://console.anthropic.com/login
   - Create account or sign in
   - Go to API Keys → Create Key
   - Copy the key

2. **GitHub Token**
   - Go to https://github.com/settings/tokens
   - Generate new token
   - Select `public_repo` scope only
   - Copy the token

### Step 3: Configure .env

Open `.env` and fill in:

```env
CLAUDE_API_KEY=your_key_here
GITHUB_TOKEN=your_token_here
GITHUB_USERNAME=your_github_username
WHATSAPP_CHAT_1_NAME=Job Opportunities
WHATSAPP_CHAT_2_NAME=Finance Alerts
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=job_matcher_db
```

**Chat Names**: Must match EXACTLY as shown in WhatsApp Web

### Step 4: Start Services

**Terminal 1 - MongoDB (Docker)**
```bash
docker run -p 27017:27017 mongo:latest
```

**Terminal 2 - Backend**
```bash
python backend/main.py
```

**Terminal 3 - Frontend**
```bash
cd frontend
npm start
```

Visit: http://localhost:3000

---

## How It Works

### 1. Upload Resume
- Click "Upload Resume"
- Select your PDF
- System extracts: Skills, Experience, Education

### 2. Scan WhatsApp
- Make sure WhatsApp Web is logged in
- Click "Start WhatsApp Scan"
- Wait for QR code scan
- System finds job links in your 2 chats

### 3. Process Job
- Copy job link from results
- Click "Process & Tailor Resume"
- System:
  - ✅ Matches your skills to job
  - ✅ Tailors resume (highlights relevant skills)
  - ✅ Generates cover letter
  - ✅ Includes your GitHub projects

### 4. Track & Apply
- View all jobs in "My Jobs"
- Update status (Pending/Matched/Applied)
- See what changed in each resume
- Track application links

### 5. Chat with Claude
- Ask about job matches
- Get resume improvement tips
- Strategy for applications

---

## Troubleshooting

### WhatsApp Scan Issues
✅ WhatsApp Web is logged in and shows chats  
✅ Chat names in .env match exactly in WhatsApp  
✅ Reload WhatsApp Web before starting scan  

### MongoDB Won't Connect
```bash
# Check if running
docker ps

# If not, start it:
docker run -d -p 27017:27017 mongo:latest
```

### "Module not found" errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Or in frontend:
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Claude API Errors
- Check API key is correct
- Verify account has credits
- Check internet connection

---

## Database Schema

Jobs are stored in MongoDB with:
- Job link & company info
- Match score (0-100)
- Tailored resume with changes
- Generated cover letter
- Your relevant GitHub projects
- Application status & link

---

## Development Mode

### Add Logging
```python
# In backend/main.py
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Test Claude Integration
```python
from backend.services.claude_service import ClaudeService
claude = ClaudeService("your-key")
result = claude.match_job_skills({"skills": ["Python"]}, "Job description")
```

### Enable Headless WhatsApp Scraping
```python
# In whatsapp_scraper.py
# chrome_options.add_argument("--headless")  # Uncomment
```

---

## Deploy to Cloud

### Using Docker:
```bash
# Build images
docker build -t job-matcher-backend .
docker build -f Dockerfile.frontend -t job-matcher-frontend .

# Run with docker-compose
docker-compose up -d
```

### Environment Variables (Production):
```
- Use AWS Secrets Manager or similar
- Never commit .env file
- Rotate API keys regularly
```

---

## Next Steps

1. ✅ Complete setup
2. ✅ Upload your resume
3. ✅ Scan WhatsApp chats
4. ✅ Process first job
5. ✅ Check tailored resume
6. ✅ Apply with generated materials
7. ✅ Track your progress

---

**Questions? Check the main README.md or troubleshoot above!**
