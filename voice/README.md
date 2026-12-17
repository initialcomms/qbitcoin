# Gunkai local voice prototype (experimental)

This is a **working-code prototype, not a tested or production-ready release**. It is not integrated with QBitcoin Cockpit or network nodes yet. The assistant cannot read live node data or execute commands.

## Ubuntu 24.04 quick start

Install ffmpeg, Python 3.12 and a local Ollama server. Follow Ollama's official installation instructions; then run:

```bash
ollama pull llama3.2:3b
cd qbitcoin/voice
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --host 127.0.0.1 --port 8765
```

Open **http://127.0.0.1:8765** on the *same computer*. Allow microphone access, press Start talking, speak, then press Stop and ask. Your browser records audio, the local faster-whisper model transcribes it, and local Ollama generates a reply. First run downloads the Whisper model; subsequent inference is local. Ollama must be installed and running with the named model.

For optional spoken replies, install Piper separately and download a compatible voice model, then set `PIPER_MODEL=/absolute/path/to/voice.onnx` before launching the server. Without Piper the prototype still returns text.

## Security and limitations

- **Do not expose port 8765 to the internet or your LAN.** There is no authentication, rate limiting or production security hardening.
- No wallet actions, system commands, admin operations or network tools are exposed.
- The microphone is accessed only after the button is pressed; audio is sent to the localhost server. No third-party speech API is called.
- The browser must be on the same machine, or behind a properly secured HTTPS/authenticated reverse proxy in a future iteration.
- Requires ffmpeg, Ollama, and a CPU capable of running the selected models; GPU acceleration is future work.
- Recording depends on browser MediaRecorder support. Browser-recorded audio is decoded with ffmpeg.
- This code has not been verified on the user's hardware. Test microphone permissions, latency, offline operation and errors before any broader release.

## Next

Add integration with authenticated read-only Cockpit network status, test on Ubuntu, then build explicit confirmation flows for privileged actions. Never use voice recognition alone as authentication.
