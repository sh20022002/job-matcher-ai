#!/bin/bash

# Job Matcher AI - Quick Start Script

echo "🚀 Job Matcher AI - Setup Script"
echo "================================"

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi

# Check Node
if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found. Please install Node.js 14+"
    exit 1
fi

# Create virtual environment
echo "📦 Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

# Create .env file if not exists
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cp .env.example .env
    echo "⚠️  Please edit .env file with your credentials:"
    echo "   - CLAUDE_API_KEY"
    echo "   - GITHUB_TOKEN & GITHUB_USERNAME"
    echo "   - WHATSAPP_CHAT_1_NAME & WHATSAPP_CHAT_2_NAME"
fi

# Setup frontend
echo "📦 Setting up React frontend..."
cd frontend
npm install
cd ..

# Start MongoDB (if using Docker)
echo "🗄️  Starting MongoDB..."
docker run -d -p 27017:27017 --name job-matcher-mongodb mongo:latest 2>/dev/null || true

echo ""
echo "✅ Setup complete!"
echo ""
echo "📋 Next steps:"
echo "1. Edit .env file with your credentials"
echo "2. Start backend: python backend/main.py"
echo "3. In another terminal, start frontend: cd frontend && npm start"
echo "4. Open http://localhost:3000"
