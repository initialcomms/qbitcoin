# Gunkai Voice — beginner's setup guide

**Status: experimental prototype.** This is for testers, not a finished QBitcoin installation. It has not been verified on every machine, does not yet connect to QBitcoin workers, and should **not** be exposed to the public internet.

## What you'll need
- A computer running **Ubuntu 24.04** with a microphone, speakers, and a modern browser.
- Internet for initial package/model downloads; afterwards the speech and AI processing can run locally.
- Enough free disk space for Python packages and AI models; a reasonably modern computer is recommended.
- No cryptocurrency, wallet, static IP, port forwarding, or payment is required.

## Step 1 — Install basic software
Open Terminal (Ctrl+Alt+T) and run:

```bash
sudo apt update
sudo apt install -y git python3-venv python3-pip ffmpeg curl
```

## Step 2 — Get the QBitcoin code
```bash
git clone https://github.com/initialcomms/qbitcoin.git
cd qbitcoin/voice
```

If you already cloned QBitcoin, run `git pull` inside your existing checkout instead.

## Step 3 — Install Ollama (local AI)
Follow the official Linux installation instructions at https://ollama.com/download/linux and check the installation before continuing. Then download the small test model:

```bash
ollama pull llama3.2:3b
```

Ollama must be running locally. If it isn't running as a service, start it in a separate terminal with `ollama serve`. Do not expose Ollama's API to the network.

## Step 4 — Set up the voice application
From the `qbitcoin/voice` folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --host 127.0.0.1 --port 8765
```

Keep this terminal open. The first speech-recognition request may download a Whisper model.

## Step 5 — Try it
On the **same computer**, open **http://127.0.0.1:8765** in your browser.

1. Select **Start talking** and grant microphone permission.
2. Say something simple such as “Hello Gunkai, what can you do?”
3. Select **Stop and ask**.
4. Wait for your words and the local AI's reply to appear.

**Important:** The text reply should work without Piper. Spoken replies require an optional separate Piper installation and a compatible voice model; see [the technical README](../voice/README.md). The prototype cannot truthfully report live worker counts yet.

## If something goes wrong
- **Microphone denied:** Check the browser's microphone permission and ensure no other app is monopolising it.
- **Cannot decode audio:** Check `ffmpeg -version` and try a modern Chromium/Firefox browser.
- **Ollama unavailable:** Check `ollama list` and ensure the Ollama service is running with `llama3.2:3b`.
- **Slow first answer:** Model download/loading and CPU-only inference may take time.
- **No spoken reply:** Piper is optional; text-only replies are expected until configured.
- **Can't open the page from your phone:** This initial prototype deliberately binds only to localhost for safety.

## Safety
Do **not** forward router ports or expose port 8765 publicly. The prototype has no user login or production access controls. It does not move coins, control devices, register founding members, or administer nodes. Voice is not proof of identity.

## For founding members
For now, share the repository as a **preview and voluntary local test**. Do not claim the network, registration, rewards, or installer are operational. Report bugs and hardware details in GitHub Issues: https://github.com/initialcomms/qbitcoin/issues

## What comes next
Test Ubuntu installation end-to-end; add an authenticated, read-only Cockpit status API; provide a proper installer; and later add secure opt-in distributed voice processing.
