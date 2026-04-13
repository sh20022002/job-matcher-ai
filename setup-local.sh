#!/bin/bash

# Job Matcher AI - LOCAL DEVELOPMENT QUICKSTART
# For private/local use only

clear

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║  JOB MATCHER AI - LOCAL SETUP                              ║"
echo "║  Single-user, private, local development only              ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# =========================================================================
# STEP 1: VERIFY REQUIREMENTS
# =========================================================================
echo "[1/5] Checking requirements..."

if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3.8+ not found"
    echo "   Install: brew install python@3.9  (or apt/yum)"
    exit 1
fi
echo "✅ Python installed: $(python3 --version)"

if ! command -v node &> /dev/null; then
    echo "❌ Node.js 14+ not found"
    echo "   Install: brew install node  (or download from nodejs.org)"
    exit 1
fi
echo "✅ Node.js installed: $(node --version)"

if ! command -v docker &> /dev/null; then
    echo "⚠️  Docker not found - you'll need to start MongoDB manually"
    echo "   Option 1: brew install docker-desktop"
    echo "   Option 2: brew install mongodb-community"
    echo ""
    DOCKER_MISSING=1
else
    echo "✅ Docker installed"
fi

echo ""

# =========================================================================
# STEP 2: CREATE .ENV FILE
# =========================================================================
echo "[2/5] Setting up configuration..."

if [ ! -f .env ]; then
    cp .env.example .env
    echo "✅ Created .env file"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env file and add your CLAUDE_API_KEY!"
    echo "   Get it from: https://console.anthropic.com/api/keys"
    echo ""
    read -p "Press Enter after updating .env..."
else
    echo "✅ .env file exists"
fi

echo ""

# =========================================================================
# STEP 3: SETUP PYTHON
# =========================================================================
echo "[3/5] Installing Python packages..."

if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Created virtual environment"
fi

source venv/bin/activate

echo "Installing packages..."
pip install -q -r requirements.txt
echo "✅ Python packages installed"

echo ""

# =========================================================================
# STEP 4: SETUP NODE
# =========================================================================
echo "[4/5] Installing React packages..."

cd frontend

if [ ! -d "node_modules" ]; then
    npm install -q
    echo "✅ React packages installed"
else
    echo "✅ React packages already installed"
fi

cd ..

echo ""

# =========================================================================
# STEP 5: START SERVICES
# =========================================================================
echo "[5/5] Starting services..."
echo ""

if [ ! -z "$DOCKER_MISSING" ]; then
    echo "⚠️  Please start MongoDB manually:"
    echo "   Option 1: docker run -p 27017:27017 mongo:latest"
    echo "   Option 2: mongod (if installed locally)"
    echo ""
    read -p "Press Enter when MongoDB is running..."
else
    echo "🐳 Starting MongoDB via Docker..."
    docker stop job-matcher-mongo &> /dev/null
    docker rm job-matcher-mongo &> /dev/null
    docker run -d --name job-matcher-mongo -p 27017:27017 mongo:latest &> /dev/null
    echo "✅ MongoDB started (docker)"
    sleep 3
fi

echo ""
echo "🚀 Starting Backend (port 8000)..."
cd backend
python3 main.py &
BACKEND_PID=$!
cd ..
sleep 2

echo "🚀 Starting Frontend (port 3000)..."
cd frontend
npm start &
FRONTEND_PID=$!
cd ..

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║  ✅ SETUP COMPLETE!                                        ║"
echo "╠════════════════════════════════════════════════════════════╣"
echo "║                                                            ║"
echo "║  🌐 OPEN: http://localhost:3000                           ║"
echo "║                                                            ║"
echo "║  Backend:  http://localhost:8000                          ║"
echo "║  Database: mongodb://localhost:27017                      ║"
echo "║                                                            ║"
echo "║  📖 Full guide: GETTING_STARTED_LOCAL.md                  ║"
echo "║                                                            ║"
echo "║  ⚠️  LOCAL USE ONLY - Do not expose to internet!          ║"
echo "║                                                            ║"
echo ║  To stop: Press Ctrl+C here, then close other windows      ║"
echo "║                                                            ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Wait for Ctrl+C
wait $BACKEND_PID $FRONTEND_PID
