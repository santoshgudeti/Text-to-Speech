@echo off
echo ========================================
echo Text to Voice Agent - Frontend UI
echo ========================================
echo.
echo Starting Streamlit UI...
echo UI will open in your browser automatically
echo.
call venv\Scripts\activate.bat
cd frontend
python -m streamlit run ui.py
