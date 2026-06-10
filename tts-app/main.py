"""
HOW TO RUN:
1. pip install -r requirements.txt
2. python main.py
3. Open http://localhost:8000 in your browser
"""

import os
import uuid
import time
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from supertonic import TTS

# Initialize Supertonic
tts = TTS(auto_download=True)
os.makedirs("audio_cache", exist_ok=True)

class GenerateRequest(BaseModel):
    text: str
    language: str
    voice: str

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup event: clean stale .wav files older than 1 hour
    now = time.time()
    for f in os.listdir("audio_cache"):
        if f.endswith(".wav"):
            path = os.path.join("audio_cache", f)
            if os.path.isfile(path) and os.stat(path).st_mtime < now - 3600:
                try:
                    os.remove(path)
                except Exception:
                    pass
    yield

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

app.mount("/audio_cache", StaticFiles(directory="audio_cache"), name="audio_cache")

@app.get("/")
def serve_index():
    return FileResponse("templates/index.html")

@app.post("/generate")
def generate(payload: GenerateRequest):
    if payload.language not in ["en", "hi"]:
        raise HTTPException(status_code=400, detail="Language must be 'en' or 'hi'")
    if payload.voice not in tts.voice_style_names:
        raise HTTPException(status_code=400, detail=f"Voice must be one of {tts.voice_style_names}")
    
    filepath = os.path.join("audio_cache", f"{uuid.uuid4()}.wav")
    
    voice_style = tts.get_voice_style(payload.voice)
    out = tts.synthesize(text=payload.text, voice_style=voice_style, lang=payload.language)
    
    # out[0] contains the audio np.ndarray
    tts.save_audio(out[0], filepath)
    
    return FileResponse(filepath, media_type="audio/wav")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
