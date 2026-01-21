import whisper
import os
import torch

class STTEngine:
    def __init__(self, model_size="base"):
        # Check for FFmpeg first
        import shutil
        if not shutil.which("ffmpeg"):
            print("WARNING: 'ffmpeg' not found in PATH. Voice transcription (Whisper) will fail.")
        
        device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Loading Whisper model '{model_size}' on {device}...")
        self.model = whisper.load_model(model_size, device=device)
    
    def transcribe(self, audio_path: str) -> str:
        # language='hi' enforces Hindi transcription
        result = self.model.transcribe(audio_path, language="hi")
        return result["text"]
