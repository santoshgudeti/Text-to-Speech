# Text to Voice Agent 🎤

A complete **local AI project** that converts text to natural-sounding human voice using:
- **LLaMA 3.1 8B** (via Ollama) for text enhancement
- **pyttsx3** for offline voice generation
- **FastAPI** backend
- **Streamlit** frontend

**100% offline** after initial setup - no external APIs required!

---

## 🚀 Quick Start

### Prerequisites
1. **Python 3.9+** installed
2. **Ollama** installed ([download here](https://ollama.ai/))

### Installation

#### Step 1: Clone the repository
```bash
git clone <your-repo-url>
cd voice-agent
```

#### Step 2: Install Ollama and pull LLaMA 3.1
```bash
# Download and install Ollama from https://ollama.ai/
# Then pull the LLaMA 3.1 model:
ollama pull llama3.1:8b
```

#### Step 3: Set up virtual environment and install dependencies

**On Windows:**
```bash
# Run the installation script
install.bat
```

**On Linux/Mac:**
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## 🎯 Running the Application

### Option 1: Using Batch Files (Windows)

**Terminal 1 - Start Backend:**
```bash
start_backend.bat
```

**Terminal 2 - Start Frontend:**
```bash
start_frontend.bat
```

### Option 2: Manual Commands

**Terminal 1 - Start Backend:**
```bash
# Activate virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Start backend server
cd backend
uvicorn app:app --reload
```
Backend will run on: `http://localhost:8000`

**Terminal 2 - Start Frontend:**
```bash
# Activate virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Start frontend UI
cd frontend
streamlit run ui.py
```
Frontend will open automatically in your browser at: `http://localhost:8501`

---

## 📁 Project Structure

```
voice-agent/
│
├── backend/
│   └── app.py              # FastAPI server (LLaMA + pyttsx3 integration)
│
├── frontend/
│   └── ui.py               # Streamlit UI (text input + audio player)
│
├── audio/                  # Generated audio files stored here
│   └── .gitignore          # Audio files excluded from git
│
├── venv/                   # Virtual environment (not tracked)
│
├── requirements.txt        # All Python dependencies
├── install.bat            # Windows installation script
├── start_backend.bat      # Windows backend launcher
├── start_frontend.bat     # Windows frontend launcher
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

---

## 🔧 How It Works

1. **User enters text** in the Streamlit UI
2. **Text is sent** to FastAPI backend via HTTP POST
3. **LLaMA 3.1 enhances** the text (optional, makes it more natural and conversational)
4. **pyttsx3 converts** the enhanced text to speech
5. **Audio is returned** and played in the browser with download option

---

## 🎨 Features

✅ Completely offline after setup  
✅ Natural-sounding voice generation  
✅ LLM-powered text enhancement  
✅ Simple, clean UI  
✅ Audio download option  
✅ Real-time model status checks  
✅ Multi-language support (via pyttsx3)  
✅ No API keys or external services required  

---

## 🌐 API Endpoints

### Backend (http://localhost:8000)

- `GET /` - Health check
- `GET /health` - Detailed health status
- `POST /generate` - Generate voice from text
  ```json
  {
    "text": "Your text here",
    "use_llm": true,
    "language": "en"
  }
  ```
- `GET /audio/{filename}` - Retrieve audio file
- `GET /models/check` - Check available Ollama models
- `DELETE /audio/{filename}` - Delete audio file

---

## 🛠️ Troubleshooting

### Backend won't start
- Ensure Ollama is running: `ollama list`
- Check if LLaMA 3.1 is installed: `ollama pull llama3.1:8b`
- Verify virtual environment is activated

### "LLaMA 3.1 not found" warning
- Run: `ollama pull llama3.1:8b`
- Restart the backend server

### Import errors
- Activate virtual environment: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/Mac)
- Reinstall dependencies: `pip install -r requirements.txt`

### Audio not playing
- Check browser console for errors
- Verify backend is running on port 8000
- Check `audio/` folder permissions

---

## 📋 Requirements

- Python 3.9+
- 4GB+ RAM recommended
- ~2GB disk space (for LLaMA model)
- Ollama installed and running
- Windows/Linux/Mac OS

---

## 🔒 Privacy & Security

- **100% Local**: All processing happens on your machine
- **No Data Collection**: No telemetry or external API calls
- **No Internet Required**: Works completely offline after setup
- **Open Source**: All code is transparent and auditable

---

## 📦 Dependencies

### Core
- FastAPI - Modern web framework
- Uvicorn - ASGI server
- Streamlit - Frontend UI framework
- Ollama - LLM interface
- pyttsx3 - Text-to-speech engine

### Full list
See `requirements.txt` for complete dependency list

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project uses:
- Ollama (MIT)
- pyttsx3 (MPL 2.0)
- FastAPI (MIT)
- Streamlit (Apache 2.0)

---

## 🙏 Acknowledgments

- **Ollama** for providing local LLM access
- **pyttsx3** for offline TTS capabilities
- **FastAPI** for the excellent web framework
- **Streamlit** for the simple UI framework

---

**Enjoy your local AI voice agent! 🎉**
