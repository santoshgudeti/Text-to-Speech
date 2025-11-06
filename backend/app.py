"""
Backend API for Text to Voice Agent
This FastAPI server connects LLaMA 3.1 (via Ollama) and XTTS-v2 (Coqui TTS)
to generate natural-sounding voice from text input.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import ollama
from typing import Any, Dict
import pyttsx3
import os
import uuid
from datetime import datetime
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(title="Text to Voice Agent API")

# Add CORS middleware to allow requests from Streamlit frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize TTS engine (pyttsx3)
logger.info("Initializing pyttsx3 TTS engine...")
tts_engine = pyttsx3.init()
logger.info("pyttsx3 TTS engine initialized successfully!")

# Audio output directory
AUDIO_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "audio")
os.makedirs(AUDIO_DIR, exist_ok=True)

# Request model
class TextInput(BaseModel):
    text: str
    use_llm: bool = True  # If True, process text through LLaMA first
    language: str = "en"  # Language for TTS
    speaker_wav: str | None = None  # Optional: path to reference speaker audio


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "running",
        "service": "Text to Voice Agent",
        "models": {
            "llm": "LLaMA 3.1 8B (via Ollama)",
            "tts": "pyttsx3"
        }
    }


@app.get("/health")
async def health_check():
    """Check if Ollama and TTS models are ready"""
    try:
        # Test Ollama connection
        ollama.list()
        return {
            "status": "healthy",
            "ollama": "connected",
            "tts": "loaded"
        }
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        raise HTTPException(status_code=503, detail=f"Service unavailable: {str(e)}")


@app.post("/generate")
async def generate_voice(input_data: TextInput):
    """
    Main endpoint: Generate voice from text
    
    Flow:
    1. If use_llm=True: Process text through LLaMA 3.1 to make it more natural
    2. Convert the processed text to speech using XTTS-v2
    3. Return the audio file path
    """
    try:
        processed_text = input_data.text
        
        # Step 1: Process text through LLaMA (optional but recommended)
        if input_data.use_llm:
            logger.info("Processing text through LLaMA 3.1...")
            try:
                # Call Ollama with LLaMA 3.1 model
                response = ollama.chat(
                    model='llama3.1:8b',
                    messages=[{
                        'role': 'system',
                        'content': 'You are a helpful assistant. Rephrase the user\'s text to make it sound more natural and conversational while keeping the same meaning. Keep it concise.'
                    }, {
                        'role': 'user',
                        'content': input_data.text
                    }]
                )
                # Extract content from response
                if isinstance(response, dict) and 'message' in response:
                    processed_text = response['message']['content']  # type: ignore
                    logger.info(f"LLaMA output: {processed_text}")
                else:
                    processed_text = input_data.text
            except Exception as e:
                logger.warning(f"LLaMA processing failed: {str(e)}. Using original text.")
                processed_text = input_data.text
        
        # Step 2: Convert text to speech using pyttsx3
        logger.info("Generating speech with pyttsx3...")
        
        # Generate unique filename
        audio_filename = f"voice_{uuid.uuid4().hex[:8]}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3"
        audio_path = os.path.join(AUDIO_DIR, audio_filename)
        
        # Generate speech
        tts_engine.save_to_file(processed_text, audio_path)
        tts_engine.runAndWait()
        
        logger.info(f"Audio generated successfully: {audio_filename}")
        
        return {
            "success": True,
            "original_text": input_data.text,
            "processed_text": processed_text,
            "audio_file": audio_filename,
            "audio_path": f"/audio/{audio_filename}"
        }
        
    except Exception as e:
        logger.error(f"Error generating voice: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to generate voice: {str(e)}")


@app.get("/audio/{filename}")
async def get_audio(filename: str):
    """Serve generated audio files"""
    audio_path = os.path.join(AUDIO_DIR, filename)
    
    if not os.path.exists(audio_path):
        raise HTTPException(status_code=404, detail="Audio file not found")
    
    return FileResponse(
        audio_path,
        media_type="audio/mpeg",
        filename=filename
    )


@app.get("/models/check")
async def check_models():
    """Check if required models are available"""
    try:
        # Check Ollama models
        models = ollama.list()
        llama_available = any('llama3.1' in model['name'] for model in models.get('models', []))
        
        return {
            "ollama_connected": True,
            "llama_3.1_available": llama_available,
            "tts_loaded": True,
            "available_models": [model['name'] for model in models.get('models', [])]
        }
    except Exception as e:
        return {
            "ollama_connected": False,
            "error": str(e)
        }


@app.delete("/audio/{filename}")
async def delete_audio(filename: str):
    """Delete a specific audio file"""
    audio_path = os.path.join(AUDIO_DIR, filename)
    
    if not os.path.exists(audio_path):
        raise HTTPException(status_code=404, detail="Audio file not found")
    
    try:
        os.remove(audio_path)
        return {"success": True, "message": f"Deleted {filename}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete file: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
