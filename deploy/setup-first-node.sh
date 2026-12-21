#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="$(pwd)"
if [[ ! -f "$REPO/network/coordinator.py" ]]; then echo "Run from the cloned QBitcoin repository"; exit 1; fi
command -v python3 >/dev/null || { echo "Python 3 is required"; exit 1; }
command -v systemctl >/dev/null || { echo "systemd is required"; exit 1; }
umask 077
mkdir -p "$HOME/.config/qbitcoin" "$HOME/.config/systemd/user" "$HOME/.local/share/cockpit/qbitcoin"
if [[ ! -s "$HOME/.config/qbitcoin/coordinator-token" ]]; then
  python3 -c 'import secrets; print(secrets.token_urlsafe(32))' > "$HOME/.config/qbitcoin/coordinator-token"
fi
chmod 600 "$HOME/.config/qbitcoin/coordinator-token"
cat > "$HOME/.config/systemd/user/qbitcoin-coordinator.service" <<EOF
[Unit]
Description=QBitcoin loopback-only LAN coordinator demonstration
After=network.target

[Service]
Type=simple
WorkingDirectory=$REPO
ExecStart=%h/.config/qbitcoin/run-coordinator.sh
Restart=on-failure
RestartSec=3
NoNewPrivileges=true
PrivateTmp=true

[Install]
WantedBy=default.target
EOF
# Coordinator currently accepts --token, not --token-file. Use a small wrapper
# so the token never appears in the service file; it will still be visible to
# same-user process inspection while running (demo only).
cat > "$HOME/.config/qbitcoin/run-coordinator.sh" <<EOF
#!/usr/bin/env bash
set -euo pipefail
TOKEN=\$(cat "\$HOME/.config/qbitcoin/coordinator-token")
exec /usr/bin/python3 "$REPO/network/coordinator.py" --host 127.0.0.1 --port 8765 --token "\$TOKEN"
EOF
chmod 700 "$HOME/.config/qbitcoin/run-coordinator.sh"
cp "$REPO/cockpit/qbitcoin/"* "$HOME/.local/share/cockpit/qbitcoin/"
systemctl --user daemon-reload
echo "Installed local QBitcoin coordinator user service and Cockpit extension."
echo "Open Cockpit and press Start coordinator; service is loopback-only."
echo "Cockpit package may need installation: sudo apt install cockpit && sudo systemctl enable --now cockpit.socket"
echo "NOTE: test-only shared token; do not expose port 8765 to the internet."
