# 🎯 LOCAL USE ONLY - README

This is the local quickstart guide for Job Matcher AI. It's designed for a single user on a private development machine.

## 🚀 Start the local app

### Windows
```bat
setup-local.bat
```

### Mac/Linux
```bash
chmod +x setup-local.sh
./setup-local.sh
```

Then open:

- Frontend: `http://localhost:3000`
- Backend: `http://localhost:8000`

## 🧩 What the local setup does

The script will:

1. Create a local Python virtual environment
2. Install backend dependencies
3. Install frontend dependencies
4. Start MongoDB via Docker if available
5. Launch the FastAPI backend
6. Launch the React frontend

## ✅ Requirements

- Python 3.8+
- Node.js 14+
- Chrome or Chromium browser
- Docker (recommended for MongoDB)
- Claude API key

## 🔧 Quick local workflow

1. Run the setup script
2. Edit `.env` and add your `CLAUDE_API_KEY`
3. Open WhatsApp Web in Chrome
4. Use the app to upload a resume, scan chats, and process jobs

## 📦 Local config

Copy `.env.example` to `.env` and fill in the values.

```env
CLAUDE_API_KEY=sk-ant-xxxxxxxxxxxxx
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=job_matcher_db
GITHUB_TOKEN=
GITHUB_USERNAME=
WHATSAPP_CHAT_1_NAME=
WHATSAPP_CHAT_2_NAME=
BACKEND_PORT=8000
FRONTEND_PORT=3000
```

- `WHATSAPP_CHAT_*` are optional but required for WhatsApp scanning.
- `GITHUB_TOKEN` is optional for GitHub project fetching.

## 🗂️ Project files

```text
job-matcher-ai/
├── backend/           # Python FastAPI backend
│   ├── main.py
│   └── services/     # Claude, GitHub, WhatsApp, PDF extraction
├── frontend/          # React UI
├── data/              # Stored resumes and job records
├── .env.example       # Local env template
├── setup-local.bat    # Windows quickstart
├── setup-local.sh     # Mac/Linux quickstart
└── README.md          # Project overview
```

## 🔍 Common issues

### WhatsApp scan fails
- Use Chrome/Chromium with WhatsApp Web already logged in.
- Make sure the chat names in `.env` match exactly.
- Keep the browser active while the scraper runs.

### MongoDB doesn't start
- Docker available: `docker run -p 27017:27017 mongo:latest`
- Docker unavailable: start a local MongoDB instance manually.

### Setup script pauses on `.env`
- The script creates `.env` from `.env.example`.
- Update `CLAUDE_API_KEY` before continuing.

## ⚠️ Important note

This setup is for local development only.

- Do not expose ports 3000 or 8000 publicly.
- Do not use this version for production.
- Keep your API keys private.

## 📘 Need more detail?

Read `GETTING_STARTED_LOCAL.md` for a complete setup guide and troubleshooting tips.

---

**Ready to go?** Run `setup-local.bat` on Windows or `./setup-local.sh` on Mac/Linux.
