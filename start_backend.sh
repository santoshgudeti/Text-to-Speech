#!/bin/bash

echo "========================================"
echo "Text to Voice Agent - Backend Server"
echo "========================================"
echo ""
echo "Starting FastAPI backend..."
echo "Backend will run on: http://localhost:8000"
echo ""

# Activate virtual environment
source venv/bin/activate

# Start backend
cd backend
python -m uvicorn app:app --reload --host 0.0.0.0 --port 8000
