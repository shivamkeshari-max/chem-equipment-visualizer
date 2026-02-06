@echo off
REM Setup script for Chemical Equipment Visualizer (Windows)
REM This script will install all dependencies and initialize the project

echo ================================
echo Chemical Equipment Visualizer Setup
echo ================================
echo.

REM Check Python
echo Checking Python installation...
python --version

REM Setup Backend
echo.
echo Setting up Backend...
cd backend

REM Create virtual environment
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing Python dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Initialize database
echo Initializing database...
python manage.py makemigrations
python manage.py migrate

echo Backend setup complete!
echo To run backend: cd backend ^&^& venv\Scripts\activate.bat ^&^& python manage.py runserver

cd ..

REM Setup Frontend
echo.
echo Setting up Frontend (Web)...
cd frontend-web

REM Check if npm is installed
where npm >nul 2>nul
if errorlevel 1 (
    echo npm is required but not installed. Please install Node.js from https://nodejs.org
    exit /b 1
)

echo Installing Node dependencies...
call npm install

echo Frontend setup complete!
echo To run frontend: cd frontend-web ^&^& npm start

cd ..

REM Setup Desktop Frontend
echo.
echo Setting up Desktop Frontend...
cd frontend-desktop

REM Create virtual environment
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing Python dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo Desktop frontend setup complete!
echo To run desktop: cd frontend-desktop ^&^& venv\Scripts\activate.bat ^&^& python main.py

cd ..

echo.
echo ================================
echo Setup Complete! 
echo ================================
echo.
echo Next steps:
echo.
echo 1. Backend (Command Prompt 1):
echo    cd backend
echo    venv\Scripts\activate.bat
echo    python manage.py runserver
echo.
echo 2. Web Frontend (Command Prompt 2):
echo    cd frontend-web
echo    npm start
echo.
echo 3. Desktop Frontend (Command Prompt 3):
echo    cd frontend-desktop
echo    venv\Scripts\activate.bat
echo    python main.py
echo.
echo Then test by uploading sample_equipment_data.csv in the web or desktop app!
echo.
pause
