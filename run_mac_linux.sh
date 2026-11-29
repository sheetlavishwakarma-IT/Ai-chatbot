#!/usr/bin/env bash
# =====================================================================
# Goel Institute of Technology & Management (GITM), Lucknow
# AI College Assistant Chatbot - Mac / Linux Runner Script
# =====================================================================

cd "$(dirname "$0")"

echo "====================================================================="
echo "   Goel Institute of Technology & Management (GITM), Lucknow"
echo "               AI College Assistant Chatbot"
echo "====================================================================="
echo ""

# Find Python 3
if command -v python3 &>/dev/null; then
    PYTHON_CMD=python3
elif command -v python &>/dev/null; then
    PYTHON_CMD=python
else
    echo "[ERROR] Python 3 is not installed!"
    echo "Please install Python 3.9+ from https://www.python.org/"
    exit 1
fi

echo "[1/3] Using Python: $($PYTHON_CMD --version)"

# Create virtualenv if not exists
if [ ! -d "venv" ]; then
    echo "[2/3] Creating virtual environment 'venv'..."
    $PYTHON_CMD -m venv venv
fi

# Activate venv
source venv/bin/activate

echo "[2/3] Installing / verifying required libraries..."
pip install -r requirements.txt >/dev/null 2>&1

# Ensure .env exists
if [ ! -f ".env" ]; then
    cp .env.example .env
fi

# Ensure database exists
if [ ! -f "database/college.db" ]; then
    echo "Seeding GITM database..."
    python scripts/seed_gitm_data.py
fi

echo ""
echo "[3/3] Starting the College Chatbot server..."
echo "---------------------------------------------------------------------"
echo "Student Chatbot URL: http://127.0.0.1:5001"
echo "Admin Portal URL:    http://127.0.0.1:5001/admin/login"
echo "---------------------------------------------------------------------"
echo "Press CTRL+C anytime to stop the server."
echo ""

# Open browser if on macOS
if [[ "$OSTYPE" == "darwin"* ]]; then
    sleep 1 && open "http://127.0.0.1:5001" &
fi

python app.py
