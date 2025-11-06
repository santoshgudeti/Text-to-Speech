"""
Frontend UI for Text to Voice Agent
Simple Streamlit interface for text input and audio playback
"""

import streamlit as st
import requests
import os
import time

# Backend API configuration
BACKEND_URL = "http://localhost:8000"

# Page configuration
st.set_page_config(
    page_title="Text to Voice Agent",
    page_icon="🎤",
    layout="centered"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .stTextArea textarea {
        font-size: 1.1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="main-header">🎤 Text to Voice Agent</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Powered by LLaMA 3.1 & pyttsx3 | 100% Local AI</p>', unsafe_allow_html=True)

# Sidebar - Settings and Info
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Check backend health
    st.subheader("System Status")
    
    try:
        health_response = requests.get(f"{BACKEND_URL}/health", timeout=5)
        if health_response.status_code == 200:
            st.success("✅ Backend Connected")
        else:
            st.error("❌ Backend Error")
    except Exception as e:
        st.error(f"❌ Backend Offline\n{str(e)}")
    
    # Check models
    try:
        models_response = requests.get(f"{BACKEND_URL}/models/check", timeout=5)
        if models_response.status_code == 200:
            data = models_response.json()
            if data.get("llama_3.1_available"):
                st.success("✅ LLaMA 3.1 Ready")
            else:
                st.warning("⚠️ LLaMA 3.1 not found")
                st.info("Run: `ollama pull llama3.1:8b`")
            
            if data.get("tts_loaded"):
                st.success("✅ XTTS-v2 Loaded")
    except:
        pass
    
    st.markdown("---")
    
    # Options
    st.subheader("Options")
    use_llm = st.checkbox(
        "Use LLaMA for text enhancement",
        value=True,
        help="Process text through LLaMA to make it more natural before TTS"
    )
    
    language = st.selectbox(
        "Language",
        ["en", "es", "fr", "de", "it", "pt", "pl", "tr", "ru", "nl", "cs", "ar", "zh-cn", "ja"],
        index=0,
        help="Text-to-speech output language"
    )
    
    st.markdown("---")
    
    # Info
    st.subheader("ℹ️ About")
    st.markdown("""
    **Models:**
    - 🧠 LLaMA 3.1 8B (Ollama)
    - 🎙️ pyttsx3 (Offline TTS)
    
    **Features:**
    - 100% offline after setup
    - Natural voice generation
    - Multi-language support
    - LLM text enhancement
    """)

# Main content area
st.markdown("### 📝 Enter Your Text")

# Text input
user_text = st.text_area(
    "Type or paste your text here:",
    height=150,
    placeholder="Example: Hello! I am a locally running AI voice agent. I can convert any text to natural-sounding speech.",
    help="Enter the text you want to convert to speech"
)

# Generate button
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    generate_button = st.button(
        "🎙️ Generate Voice",
        type="primary",
        use_container_width=True
    )

# Processing and output
if generate_button:
    if not user_text.strip():
        st.warning("⚠️ Please enter some text first!")
    else:
        # Show loading state
        with st.spinner("🤖 Processing..."):
            try:
                # Make API request
                response = requests.post(
                    f"{BACKEND_URL}/generate",
                    json={
                        "text": user_text,
                        "use_llm": use_llm,
                        "language": language
                    },
                    timeout=60  # Allow up to 60 seconds for processing
                )
                
                if response.status_code == 200:
                    result = response.json()
                    
                    # Success message
                    st.success("✅ Voice generated successfully!")
                    
                    # Show processed text if LLM was used
                    if use_llm and result.get("processed_text") != result.get("original_text"):
                        st.markdown("### 🧠 LLaMA Enhanced Text:")
                        st.info(result.get("processed_text"))
                    
                    # Get audio file
                    audio_url = f"{BACKEND_URL}{result.get('audio_path')}"
                    audio_response = requests.get(audio_url)
                    
                    if audio_response.status_code == 200:
                        # Display audio player
                        st.markdown("### 🔊 Generated Audio:")
                        st.audio(audio_response.content, format="audio/mpeg")
                        
                        # Download button
                        st.download_button(
                            label="📥 Download Audio",
                            data=audio_response.content,
                            file_name=result.get("audio_file"),
                            mime="audio/mpeg"
                        )
                    else:
                        st.error("Failed to retrieve audio file")
                else:
                    st.error(f"❌ Error: {response.json().get('detail', 'Unknown error')}")
                    
            except requests.exceptions.Timeout:
                st.error("⏱️ Request timed out. The text might be too long or the backend is busy.")
            except requests.exceptions.ConnectionError:
                st.error("🔌 Cannot connect to backend. Make sure it's running on http://localhost:8000")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

# Example texts
with st.expander("💡 Try these examples"):
    examples = [
        "Hello! I am a locally running AI voice agent.",
        "The weather today is absolutely wonderful, perfect for a walk in the park.",
        "Artificial intelligence is transforming how we interact with technology.",
        "Welcome to the future of voice synthesis, powered entirely by local AI models."
    ]
    
    for i, example in enumerate(examples, 1):
        if st.button(f"Example {i}", key=f"example_{i}"):
            st.session_state.example_text = example
            st.rerun()

# Handle example selection
if "example_text" in st.session_state:
    user_text = st.session_state.example_text
    del st.session_state.example_text

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #888;'>Built with FastAPI + Streamlit | No external APIs required</p>",
    unsafe_allow_html=True
)
