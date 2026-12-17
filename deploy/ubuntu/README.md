# QBitcoin Ubuntu development server (experimental)

This is a **local development-host bootstrap**, not a working QBitcoin network, production server, Genesis controller or one-click founding-member installer.

## Prerequisites
- Fresh Ubuntu 24.04 LTS VM or host; sudo access and internet for package downloads.
- Snapshot or backup first. Review the shell script before running it.
- Run only on a machine you control. No DigitalOcean subscription is required.

## Run
```bash
git clone https://github.com/initialcomms/qbitcoin.git
cd qbitcoin
less deploy/ubuntu/bootstrap.sh
sudo bash deploy/ubuntu/bootstrap.sh
```

The script installs Git, Python, Cockpit and basic tooling, and clones QBitcoin to `/opt/qbitcoin`. It does **not** open ports, configure firewall rules, enable Cockpit, start QBitcoin, install Ollama, or provision Home Assistant.

## Cockpit (trusted local network only)
Follow `cockpit/README.md` to install the QBitcoin Cockpit extension. If you enable `cockpit.socket`, use a VPN or private management network; **never expose port 9090 publicly**. Keep SSH restricted to trusted administrators.

## Planned deployment modes
- **Genesis / Gunkai controller:** separately provisioned, tightly restricted; private signing keys never checked into Git.
- **Secondary coordinator:** own cryptographic identity; no Genesis administrator privileges; secure outbound registration (not yet implemented).
- **Worker:** least-privileged outbound connections (not yet implemented).
- **Home Assistant:** optional install, connect-existing, or skip; keep local and separate (not yet implemented).
- **Personal AI:** Ollama and models are optional; not installed by this script.

## Security and status
This bootstrap is **untested on a live Ubuntu host**. Inspect and test in a disposable VM before using it with founding members. Do not forward all ports, publish private keys, or assume the demo scheduler is a live cryptocurrency network. No live server is created by committing these files.
