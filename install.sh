#!/bin/bash

echo "========================================"
echo "Text to Voice Agent - Installation"
echo "========================================"
echo ""
echo "This will install all required dependencies"
echo "for the Text to Voice Agent project."
echo ""
echo "Prerequisites:"
echo "- Python 3.9 or higher"
echo "- Ollama installed (download from https://ollama.ai/)"
echo ""
read -p "Press enter to continue..."

echo ""
echo "Step 1: Creating virtual environment..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    echo "Please ensure Python 3.9+ is installed"
    exit 1
fi

echo "Virtual environment created successfully!"
echo ""

echo "Step 2: Activating virtual environment..."
source venv/bin/activate

echo ""
echo "Step 3: Upgrading pip..."
python -m pip install --upgrade pip

echo ""
echo "Step 4: Installing core dependencies..."
echo "This may take a few minutes..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo ""
echo "========================================"
echo "Installation Complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Make sure Ollama is running"
echo "2. Pull LLaMA model: ollama pull llama3.1:8b"
echo "3. Start backend: ./start_backend.sh"
echo "4. Start frontend: ./start_frontend.sh"
echo ""
echo "Your application is ready to use!"
echo ""
