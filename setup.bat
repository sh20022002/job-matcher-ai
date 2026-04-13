@echo off
REM Job Matcher AI - Quick Start Script

echo 🚀 Job Matcher AI - Setup Script
echo ================================

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.8+
    exit /b 1
)

REM Check Node
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js not found. Please install Node.js 14+
    exit /b 1
)

REM Create virtual environment
echo 📦 Creating Python virtual environment...
python -m venv venv
call venv\Scripts\activate.bat

REM Install Python dependencies
echo 📦 Installing Python dependencies...
pip install -r requirements.txt

REM Create .env file if not exists
if not exist .env (
    echo 📝 Creating .env file...
    copy .env.example .env
    echo ⚠️  Please edit .env file with your credentials:
    echo    - CLAUDE_API_KEY
    echo    - GITHUB_TOKEN ^& GITHUB_USERNAME
    echo    - WHATSAPP_CHAT_1_NAME ^& WHATSAPP_CHAT_2_NAME
)

REM Setup frontend
echo 📦 Setting up React frontend...
cd frontend
call npm install
cd ..

echo.
echo ✅ Setup complete!
echo.
echo 📋 Next steps:
echo 1. Edit .env file with your credentials
echo 2. Start backend: python backend\main.py
echo 3. In another terminal, start frontend: cd frontend ^&^& npm start
echo 4. Open http://localhost:3000
