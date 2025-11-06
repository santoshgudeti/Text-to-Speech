#!/bin/bash

echo "========================================"
echo "Text to Voice Agent - Frontend UI"
echo "========================================"
echo ""
echo "Starting Streamlit UI..."
echo "UI will open in your browser automatically"
echo ""

# Activate virtual environment
source venv/bin/activate

# Start frontend
cd frontend
python -m streamlit run ui.py
