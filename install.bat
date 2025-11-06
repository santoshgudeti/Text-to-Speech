@echo off
echo ========================================
echo Text to Voice Agent - Installation
echo ========================================
echo.
echo This will install all required dependencies
echo for the Text to Voice Agent project.
echo.
echo Prerequisites:
echo - Python 3.9 or higher
echo - Ollama installed (download from https://ollama.ai/)
echo.
pause
echo.
echo Step 1: Creating virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo ERROR: Failed to create virtual environment
    echo Please ensure Python 3.9+ is installed
    pause
    exit /b 1
)
echo Virtual environment created successfully!
echo.
echo Step 2: Activating virtual environment...
call venv\Scripts\activate.bat
echo.
echo Step 3: Upgrading pip...
python -m pip install --upgrade pip
echo.
echo Step 4: Installing core dependencies...
echo This may take a few minutes...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Make sure Ollama is running
echo 2. Pull LLaMA model: ollama pull llama3.1:8b
echo 3. Start backend: start_backend.bat
echo 4. Start frontend: start_frontend.bat
echo.
echo Your application is ready to use!
echo.
pause
