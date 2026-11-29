@echo off
title Goel Institute (GITM) AI College Assistant
echo =====================================================================
echo    Goel Institute of Technology ^& Management (GITM), Lucknow
echo                AI College Assistant Chatbot
echo =====================================================================
echo.

cd /d "%~dp0"

echo [1/3] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.9+ from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b
)

echo [2/3] Setting up environment and dependencies...
if not exist "venv" (
    echo Creating virtual environment 'venv'...
    python -m venv venv
)

call venv\Scripts\activate.bat

echo Installing / verifying required libraries...
pip install -r requirements.txt

if not exist ".env" (
    echo Setting up .env configuration file...
    copy .env.example .env >nul
)

if not exist "database\college.db" (
    echo Seeding GITM Lucknow FAQs database...
    python scripts\seed_gitm_data.py
)

echo.
echo [3/3] Starting the College Chatbot server...
echo ---------------------------------------------------------------------
echo Student Chatbot URL: http://127.0.0.1:5001
echo Admin Portal URL:    http://127.0.0.1:5001/admin/login
echo ---------------------------------------------------------------------
echo Press CTRL+C in this window anytime to stop the server.
echo.

start http://127.0.0.1:5001
python app.py

pause
