#!/bin/bash
# Setup script for Chemical Equipment Visualizer
# This script will install all dependencies and initialize the project

set -e

echo "================================"
echo "Chemical Equipment Visualizer Setup"
echo "================================"
echo ""

# Check Python
echo "Checking Python installation..."
python --version

# Setup Backend
echo ""
echo "Setting up Backend..."
cd backend

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Initialize database
echo "Initializing database..."
python manage.py makemigrations
python manage.py migrate

echo "Backend setup complete!"
echo "To run backend: cd backend && source venv/bin/activate && python manage.py runserver"

cd ..

# Setup Frontend
echo ""
echo "Setting up Frontend (Web)..."
cd frontend-web

# Check if npm is installed
command -v npm >/dev/null 2>&1 || { echo "npm is required but not installed. Please install Node.js from https://nodejs.org"; exit 1; }

echo "Installing Node dependencies..."
npm install

echo "Frontend setup complete!"
echo "To run frontend: cd frontend-web && npm start"

cd ..

# Setup Desktop Frontend
echo ""
echo "Setting up Desktop Frontend..."
cd frontend-desktop

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo "Desktop frontend setup complete!"
echo "To run desktop: cd frontend-desktop && source venv/bin/activate && python main.py"

cd ..

echo ""
echo "================================"
echo "Setup Complete! 🎉"
echo "================================"
echo ""
echo "Next steps:"
echo ""
echo "1. Backend (Terminal 1):"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   python manage.py runserver"
echo ""
echo "2. Web Frontend (Terminal 2):"
echo "   cd frontend-web"
echo "   npm start"
echo ""
echo "3. Desktop Frontend (Terminal 3):"
echo "   cd frontend-desktop"
echo "   source venv/bin/activate"
echo "   python main.py"
echo ""
echo "Then test by uploading sample_equipment_data.csv in the web or desktop app!"
echo ""
