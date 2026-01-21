from gtts import gTTS
import pyttsx3
import os
import uuid

class TTSEngine:
    def __init__(self, output_dir="static/audio", use_online=True):
        if not os.path.isabs(output_dir):
            output_dir = os.path.abspath(output_dir)
            
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        self.use_online = use_online
        
        # Initialize offline engine just in case
        try:
            self.offline_engine = pyttsx3.init()
            # Try to set a Hindi voice if available, otherwise default
            voices = self.offline_engine.getProperty('voices')
            for voice in voices:
                if "hindi" in voice.name.lower() or "hi_in" in voice.id:
                    self.offline_engine.setProperty('voice', voice.id)
                    break
        except Exception as e:
            print(f"Offline TTS Init Warning: {e}")
            self.offline_engine = None
    
    def speak(self, text: str) -> str:
        if not text:
            return ""
            
        filename = f"{uuid.uuid4()}.mp3"
        path = os.path.join(self.output_dir, filename)
        web_path = f"/static/audio/{filename}"
        
        try:
            if self.use_online:
                try:
                    tts = gTTS(text=text, lang='hi', slow=False)
                    tts.save(path)
                    return web_path
                except Exception as e:
                    print(f"Online TTS failed, switching to offline: {e}")
                    # Fallback to offline
            
            # Offline path
            if self.offline_engine:
                 # pyttsx3 saves to wav usually, but let's try
                 # We need to save to file. 
                 self.offline_engine.save_to_file(text, path)
                 self.offline_engine.runAndWait()
                 return web_path
            else:
                return ""
                
        except Exception as e:
            print(f"TTS Error: {e}")
            return ""
