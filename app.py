from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import shutil
import os
import uuid

# ... imports ...
from agent.model_transformer import TransformerHindiModel
from agent.model_llamacpp import LlamaCppHindiModel
from agent.memory import ConversationMemory
from agent.agent import HindiAIAgent
from agent.rag import RAGEngine
from agent.stt import STTEngine
from agent.tts import TTSEngine
from vectorstore.store import VectorStore
from vectorstore.embeddings import Embeddings

app = FastAPI(title="Hindi AI Agent")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# === CONFIGURATION ===
# "llama" is best for local free usage (CPU friendly)
# "transformer" uses HuggingFace models (better if GPU available)
USE_MODEL = "llama"  
USE_ONLINE_TTS = True # Set to False for fully offline

print(f"Booting Hindi AI Agent (Mode: {USE_MODEL}, Online TTS: {USE_ONLINE_TTS})...")

# Initialize Model
model = None
try:
    if USE_MODEL == "transformer":
        model = TransformerHindiModel() 
    else:
        # Check if model exists
        if not os.path.exists("models/hindi-model.gguf"):
            print("CRITICAL: GGUF Model not found in models/hindi-model.gguf")
            print("Running download script...")
            # We could trigger it, but better to warn user
            print("Please run 'python setup_model.py' first!")
        model = LlamaCppHindiModel()
except Exception as e:
    print(f"Error loading model {USE_MODEL}: {e}")

memory = ConversationMemory(max_turns=20)
emb = Embeddings()
vs = VectorStore(dim=384)
rag = RAGEngine(emb, vs)

agent = HindiAIAgent(model=model, memory=memory, rag=rag)

# STT / TTS
print("Initializing Voice Modules...")
stt = STTEngine() # Whisper (Local)
tts = TTSEngine(output_dir="static/audio", use_online=USE_ONLINE_TTS)

# Load Knowledge
if os.path.exists("docs/sample_knowledge.txt"):
    with open("docs/sample_knowledge.txt", "r", encoding="utf8") as f:
        docs = [line.strip() for line in f if line.strip()]
    if docs:
        print(f"Loading {len(docs)} knowledge chunks...")
        vectors = [emb.embed(d) for d in docs]
        vs.add(vectors, docs)

# Mount static
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static", html=True), name="static")

class Query(BaseModel):
    text: str

@app.post("/chat")
def chat(q: Query):
    if not agent.model or not agent.model.llm and USE_MODEL == "llama":
        return {"reply": "सिस्टम त्रुटि: मॉडल लोड नहीं है। कृपया 'python setup_model.py' चलाएं। (System Error: Model not loaded)"}
    
    reply = agent.respond(q.text)
    
    audio_url = None
    if tts:
        audio_url = tts.speak(reply)
        
    return {"reply": reply, "audio_url": audio_url}

@app.post("/voice-chat")
async def voice_chat(file: UploadFile = File(...)):
    if not stt or not tts:
        return {"error": "Voice modules not initialized"}
        
    temp_filename = f"temp_{uuid.uuid4()}.wav"
    with open(temp_filename, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    try:
        # STT
        text = stt.transcribe(temp_filename)
        
        # Agent
        reply = agent.respond(text)
        
        # TTS
        audio_url = tts.speak(reply)
        
        return {
            "user_text": text,
            "reply": reply,
            "audio_url": audio_url
        }
    except Exception as e:
        return {"error": str(e)}
    finally:
        if os.path.exists(temp_filename):
            os.remove(temp_filename)

@app.get("/")
def read_root():
    return RedirectResponse(url="/static/index.html")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
