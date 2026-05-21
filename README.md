# 🤖 Job Matcher AI

A local job search assistant that scans WhatsApp chats for job leads, tailors your resume with Claude AI, and generates customized cover letters using your GitHub projects.

## Features

- **WhatsApp Chat Scraping** — Scan two WhatsApp chats for job links and extract job context.
- **Resume Extraction** — Upload a PDF resume and parse structured contact, skills, experience, and education.
- **Job Matching** — Match resume skills to job descriptions using Claude AI.
- **Resume Tailoring** — Produce tailored resume content and format for each job.
- **Cover Letter Generation** — Generate a job-specific cover letter with GitHub project insights.
- **GitHub Integration** — Fetch your top GitHub repos and summarize key learnings.
- **Job Tracking** — Store jobs, tailor results, match scores, and status updates.
- **Chat Agent** — Talk to Claude AI about resume improvements and job fit.

## Tech Stack

**Backend**
- Python 3.8+
- FastAPI
- MongoDB
- Anthropic Claude API
- Selenium / WhatsApp Web automation
- PyPDF2

**Frontend**
- React 18
- Axios
- WebSocket

## Project Structure

```text
job-matcher-ai/
├── backend/
│   ├── api/              # API route modules
│   ├── models/           # Pydantic schemas
│   ├── services/         # Business logic and integrations
│   │   ├── claude_service.py
│   │   ├── database.py
│   │   ├── github_service.py
│   │   ├── pdf_extractor.py
│   │   └── whatsapp_scraper.py
│   ├── config.py
│   └── main.py
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── App.js
│   │   └── index.js
│   └── package.json
├── data/
│   ├── jobs/
│   └── resumes/
├── requirements.txt
├── .env.example
├── README.md
└── README_LOCAL.md
```

## Prerequisites

- Python 3.8+
- Node.js 14+
- MongoDB (local or cloud)
- Chrome/Chromium browser for WhatsApp scanning
- Claude API key

## Local Setup

```bash
cd job-matcher-ai
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Then edit `.env` and add your credentials:

```env
CLAUDE_API_KEY=sk-ant-xxxxxxxxxxxxx
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=job_matcher_db
GITHUB_TOKEN=your_github_token
GITHUB_USERNAME=your_github_username
WHATSAPP_CHAT_1_NAME=Your Chat One
WHATSAPP_CHAT_2_NAME=Your Chat Two
BACKEND_PORT=8000
FRONTEND_PORT=3000
```

## Start Services

```bash
# Start backend
cd backend
python main.py

# Start frontend
cd ../frontend
npm install
npm start
```

Then open: `http://localhost:3000`

## Recommended Local Quickstart

Use the bundled local setup scripts for a faster startup:

- Windows: `setup-local.bat`
- Mac/Linux: `./setup-local.sh`

These scripts create `.env`, install dependencies, start MongoDB (Docker if available), launch the backend, and open the frontend.

## Usage

1. Upload your resume PDF.
2. Scan WhatsApp chats with WhatsApp Web open.
3. Choose a job link and process the job.
4. Review matched skills, tailored resume content, cover letter, and GitHub projects.
5. Track job status in the app.

## API Endpoints

```text
POST   /api/upload-resume
POST   /api/scrape-whatsapp
POST   /api/process-job
GET    /api/jobs
PUT    /api/jobs/{job_id}
GET    /api/github-projects
WS     /api/chat
GET    /api/health
```

## Configuration

Update the `.env` file with your local values.

### WhatsApp chat names
```
WHATSAPP_CHAT_1_NAME=Your First WhatsApp Chat
WHATSAPP_CHAT_2_NAME=Your Second WhatsApp Chat
```

### MongoDB
```
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=job_matcher_db
```

## Troubleshooting

### WhatsApp scan fails
- Ensure WhatsApp Web is logged in in Chrome.
- Verify chat names match exactly.
- Keep the browser window active during scraping.

### Resume extraction fails
- Use a text-based PDF (not scanned image).
- Keep the file size under 10MB.

### MongoDB errors
- Confirm MongoDB is running locally or use Docker.
- Check `MONGODB_URL` in `.env`.

### Claude API errors
- Confirm `CLAUDE_API_KEY` is set correctly.
- Use the key from `https://console.anthropic.com/api/keys`.

## Notes

- This repository is designed for local use and development.
- Do not expose the app publicly without adding authentication and security.
- Keep `.env` out of version control.

## Useful Files

- `README_LOCAL.md` — Local quickstart guide
- `GETTING_STARTED_LOCAL.md` — More detailed local setup
- `backend/main.py` — FastAPI server entrypoint
- `frontend/` — React user interface

---

**All tests passing:** `python -m pytest -q`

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
