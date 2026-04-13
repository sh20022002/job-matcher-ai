@echo off
REM Job Matcher AI - LOCAL DEVELOPMENT QUICKSTART
REM For private/local use only
REM This script sets up everything in one go

cls
echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║  JOB MATCHER AI - LOCAL SETUP                              ║
echo ║  Single-user, private, local development only              ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM =========================================================================
REM STEP 1: VERIFY REQUIREMENTS
REM =========================================================================
echo [1/5] Checking requirements...

python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python 3.8+ not found
    echo    Download from: https://www.python.org/downloads/
    exit /b 1
)
echo ✅ Python installed

node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js 14+ not found
    echo    Download from: https://nodejs.org/
    exit /b 1
)
echo ✅ Node.js installed

docker --version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Docker not found - you'll need to start MongoDB manually
    echo    Option 1: Install Docker: https://www.docker.com/products/docker-desktop
    echo    Option 2: Install MongoDB: https://www.mongodb.com/try/download/community
    echo.
    set "DOCKER_MISSING=1"
) else (
    echo ✅ Docker installed
)

echo.
REM =========================================================================
REM STEP 2: CREATE .ENV FILE
REM =========================================================================
echo [2/5] Setting up configuration...

if not exist .env (
    copy .env.example .env
    echo ✅ Created .env file
    echo.
    echo ⚠️  IMPORTANT: Edit .env file and add your CLAUDE_API_KEY!
    echo    Get it from: https://console.anthropic.com/api/keys
    echo.
    pause
) else (
    echo ✅ .env file exists
)

echo.
REM =========================================================================
REM STEP 3: SETUP PYTHON
REM =========================================================================
echo [3/5] Installing Python packages...

if not exist venv (
    python -m venv venv
    echo ✅ Created virtual environment
)

call venv\Scripts\activate.bat

echo Installing packages...
pip install -q -r requirements.txt
echo ✅ Python packages installed

echo.
REM =========================================================================
REM STEP 4: SETUP NODE
REM =========================================================================
echo [4/5] Installing React packages...

cd frontend
if not exist node_modules (
    call npm install -q
    echo ✅ React packages installed
) else (
    echo ✅ React packages already installed
)
cd ..

echo.
REM =========================================================================
REM STEP 5: START SERVICES
REM =========================================================================
echo [5/5] Starting services...
echo.

REM Start MongoDB
if not "%DOCKER_MISSING%"=="" (
    echo ⚠️  Please start MongoDB manually:
    echo    - Option 1: docker run -p 27017:27017 mongo:latest
    echo    - Option 2: mongod (if installed locally)
    echo.
    echo Waiting 10 seconds before starting backend...
    timeout /t 10 /nobreak
) else (
    echo 🐳 Starting MongoDB via Docker...
    docker stop job-matcher-mongo >nul 2>&1
    docker rm job-matcher-mongo >nul 2>&1
    docker run -d --name job-matcher-mongo -p 27017:27017 mongo:latest >nul 2>&1
    echo ✅ MongoDB started (docker)
    timeout /t 3 /nobreak
)

echo.
echo 🚀 Starting Backend (port 8000)...
start "Backend" python backend/main.py

timeout /t 2 /nobreak

echo 🚀 Starting Frontend (port 3000)...
start "Frontend" cmd /k "cd frontend && npm start"

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║  ✅ SETUP COMPLETE!                                        ║
echo ╠════════════════════════════════════════════════════════════╣
echo ║                                                            ║
echo ║  🌐 OPEN: http://localhost:3000                           ║
echo ║                                                            ║
echo ║  Backend:  http://localhost:8000                          ║
echo ║  Database: mongodb://localhost:27017                      ║
echo ║                                                            ║
echo ║  📖 Full guide: GETTING_STARTED_LOCAL.md                  ║
echo ║                                                            ║
echo ║  ⚠️  LOCAL USE ONLY - Do not expose to internet!          ║
echo ║                                                            ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

pause
