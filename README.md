# Hindi AI Agent

A completely modular and locally runnable Hindi AI Agent.

## Features

- **100% Local LLM**: Uses quantized **Qwen2.5-3B-Instruct** (via `llama.cpp`) for fast, private, and high-quality Hindi chat on consumer CPUs.
- **RAG Engine**: Semantic search using `sentence-transformers` (Local).
- **Voice Capabilities**: 
  - **STT**: OpenAI Whisper (run locally).
  - **TTS**: Supports Offline (`pyttsx3`) and Online (`gTTS`) text-to-speech.

## 🛠️ Installation & Setup Guide

Follow these strictly to ensure all features (Local LLM, Voice, RAG) work correctly.

### 1. Prerequisites (Crucial for Voice)
To use the **Voice Capabilities (Whisper STT)**, you **MUST** have **FFmpeg** installed and added to your system PATH.

- **Windows**:
  1. Download `ffmpeg-release-essentials.zip` from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/).
  2. Extract the folder.
  3. Copy the path to the `bin` folder (e.g., `C:\ffmpeg\bin`).
  4. Search "Edit the system environment variables" -> Environment Variables.
  5. Under "System variables", select `Path` -> Edit -> New -> Paste the path.
  6. Open a new CMD and type `ffmpeg -version` to verify.

- **Linux (Ubuntu/Debian)**:
  ```bash
  sudo apt update && sudo apt install ffmpeg
  ffmpeg -version
  ```

- **macOS**:
  ```bash
  brew install ffmpeg
  ```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```
*This installs all modular components: FastAPI, LlamaCpp, Whisper, Faiss, etc.*

### 3. Setup Local LLM (Qwen2.5-3B)
To enable the **100% Local LLM**, you need the GGUF model file. We have an automated script for this:
```bash
python setup_model.py
```
*This will download the optimized `Qwen2.5-3B-Instruct` model (~2.3GB) into the `models/` directory automatically.*

### 4. Setup RAG (Knowledge Base)
The **RAG Engine** reads from `docs/sample_knowledge.txt`.
- Edit `docs/sample_knowledge.txt`.
- Add your custom knowledge (facts, documents) in Hindi, one paragraph per line.
- The system automatically indexes these when `app.py` starts.

### 5. Run the Application
Start the AI Agent server:
```bash
python app.py
```
*Wait for initialization logs (Loading Model, Whisper, Vector Store).*

### 6. Access the UI
Open your browser and navigate to:
👉 **http://localhost:8000/static/index.html**

## ❓ Troubleshooting

### 1. "FFmpeg not found"
- **Issue**: Voice recording or playback fails.
- **Fix**: Ensure you installed FFmpeg (Step 1) and restarted your terminal/IDE. Type `ffmpeg -version` to confirm.

### 2. "Model not loaded"
- **Issue**: Chat returns a system error.
- **Fix**: You forgot to run `python setup_model.py`. The AI needs its brain (the .gguf file) to work!

### 3. "RuntimeError: out of memory"
- **Issue**: Your PC ran out of RAM.
- **Fix**: Open `agent/model_llamacpp.py` and reduce `n_ctx` from 4096 to 2048. Or ensure you have at least 4GB RAM free.

## Configuration

Edit `app.py` to change settings:
- `USE_MODEL = "llama"` (Default: Local GGUF) or `"transformer"` (HuggingFace)
- `USE_ONLINE_TTS = True` (Default: Better quality) or `False` (Robotic but 100% offline)

## Requirements
- Python 3.9+
- RAM: ~4GB minimum for the suggested 3B model.
- Disk: ~3GB for models.
