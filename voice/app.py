"""Local-only Gunkai voice prototype. Run on localhost, never expose unauthenticated."""
import io
import os
import wave
import json
import urllib.request
from pathlib import Path
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import HTMLResponse, Response
from faster_whisper import WhisperModel
import subprocess
import tempfile

app = FastAPI(title="Gunkai Local Voice Prototype")
model = None
MAX_BYTES = 8 * 1024 * 1024
OLLAMA = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = os.getenv("GUNKAI_MODEL", "llama3.2:3b")
PIPER_MODEL = os.getenv("PIPER_MODEL", "")

@app.get("/", response_class=HTMLResponse)
def home():
    return """<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><title>Gunkai Voice</title><style>body{font:18px system-ui;max-width:600px;margin:4rem auto;padding:1rem;background:#101826;color:#eef}button{padding:1rem 2rem;border:0;border-radius:12px;background:#8ee5c1;color:#101826;font-weight:bold}pre{white-space:pre-wrap}</style></head><body><h1>Gunkai · Local Voice</h1><p>Experimental, local-only. Press to record, press again to ask.</p><button id="talk">Start talking</button><p id="status">Ready</p><h3>You said</h3><pre id="heard"></pre><h3>Gunkai</h3><pre id="answer"></pre><audio id="player" controls></audio><script>
let recorder, chunks=[], stream;
const btn=document.getElementById('talk'), status=document.getElementById('status');
btn.onclick=async()=>{
 if(recorder&&recorder.state==='recording'){recorder.stop();btn.disabled=true;status.textContent='Processing locally…';return;}
 try{
 stream=await navigator.mediaDevices.getUserMedia({audio:true});
 recorder=new MediaRecorder(stream);chunks=[];
 recorder.ondataavailable=e=>chunks.push(e.data);
 recorder.onstop=async()=>{
  stream.getTracks().forEach(t=>t.stop());
  try{
   const form=new FormData();form.append('audio',new Blob(chunks,{type:recorder.mimeType}),'speech.webm');
   const res=await fetch('/ask',{method:'POST',body:form});
   const data=await res.json();if(!res.ok)throw Error(data.detail||'Request failed');
   document.getElementById('heard').textContent=data.transcript;
   document.getElementById('answer').textContent=data.answer;
   if(data.audio_available){document.getElementById('player').src='/speech?text='+encodeURIComponent(data.answer);document.getElementById('player').play().catch(()=>{});}
   status.textContent='Ready';
  }catch(e){status.textContent=e.message;}finally{btn.disabled=false;btn.textContent='Start talking';}
 };
 recorder.start();btn.textContent='Stop and ask';status.textContent='Recording…';
 }catch(e){status.textContent=e.message;}
};
</script></body></html>"""

@app.post("/ask")
async def ask(audio: UploadFile = File(...)):
    global model
    raw = await audio.read(MAX_BYTES + 1)
    if not raw or len(raw) > MAX_BYTES:
        raise HTTPException(413, "Audio must be between 1 byte and 8 MB")
    # ffmpeg decodes the browser recording to 16 kHz mono PCM.
    with tempfile.TemporaryDirectory() as directory:
        src = Path(directory) / "input.webm"
        dst = Path(directory) / "audio.wav"
        src.write_bytes(raw)
        try:
            subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-y","-i",str(src),"-ar","16000","-ac","1",str(dst)],check=True,timeout=30)
        except (subprocess.SubprocessError, FileNotFoundError):
            raise HTTPException(400, "Cannot decode audio; install ffmpeg")
        if model is None:
            model = WhisperModel(os.getenv("WHISPER_MODEL","base"),device="cpu",compute_type="int8")
        segments,_ = model.transcribe(str(dst),vad_filter=True)
        transcript = " ".join(s.text.strip() for s in segments).strip()[:2000]
    if not transcript:
        raise HTTPException(422, "No speech detected")
    payload=json.dumps({"model":MODEL_NAME,"stream":False,"prompt":"You are Gunkai, a concise local QBitcoin prototype assistant. You have NO live network status, wallet access or administrative tools. Never invent node counts or claim to perform actions. User: "+transcript+"\nAssistant:"}).encode()
    try:
        req=urllib.request.Request(OLLAMA,data=payload,headers={"Content-Type":"application/json"})
        with urllib.request.urlopen(req,timeout=120) as r:
            answer=json.load(r)["response"].strip()
    except Exception as e:
        raise HTTPException(503,"Local Ollama unavailable. Start Ollama and pull "+MODEL_NAME) from e
    return {"transcript":transcript,"answer":answer,"audio_available":bool(PIPER_MODEL)}

@app.get("/speech")
def speech(text: str):
    if not PIPER_MODEL:
        raise HTTPException(503,"Set PIPER_MODEL to an installed Piper voice model")
    if len(text)>2000:
        raise HTTPException(413,"Text too long")
    try:
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/"out.wav"
            subprocess.run(["piper","--model",PIPER_MODEL,"--output_file",str(path)],input=text,text=True,check=True,timeout=45,capture_output=True)
            return Response(path.read_bytes(),media_type="audio/wav")
    except (OSError,subprocess.SubprocessError):
        raise HTTPException(503,"Piper voice generation failed")
