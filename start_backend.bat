@echo off
echo ========================================
echo Text to Voice Agent - Backend Server
echo ========================================
echo.
echo Starting FastAPI backend...
echo Backend will run on: http://localhost:8000
echo.
call venv\Scripts\activate.bat
cd backend
python -m uvicorn app:app --reload
