#!/usr/bin/env bash
# QBitcoin early-test installer v1.0.12 — local UI and diagnostics only.
set -Eeuo pipefail
trap 'echo "Setup stopped at line $LINENO. No firewall or router changes were made." >&2' ERR
echo "QBitcoin experimental setup — no live mining, AI worker or real rewards."
echo "This script does not start a coordinator or connect remote machines."
if [[ "$(uname -s)" != "Linux" ]]; then echo "Linux required."; exit 1; fi
for cmd in git python3; do command -v "$cmd" >/dev/null || { echo "Missing $cmd; install it using your distro package manager."; exit 1; }; done
printf '\nChoose: 1) local demo/tests  2) Cockpit UI  3) both [default 1]: '
read -r choice
choice="${choice:-1}"
case "$choice" in 1|2|3) ;; *) echo "Invalid choice"; exit 1;; esac
repo="$HOME/qbitcoin"
if [[ -d "$repo/.git" ]]; then
  echo "Using existing checkout: $repo (no automatic git pull)."
elif [[ -e "$repo" ]]; then
  echo "$repo exists but is not a git checkout; leaving it untouched."; exit 1
else
  echo "Cloning QBitcoin into $repo"
  git clone https://github.com/initialcomms/qbitcoin.git "$repo"
fi
cd "$repo"
if [[ "$choice" == 1 || "$choice" == 3 ]]; then
  echo "Running local engine tests..."
  python3 -m unittest -v test_engine.py
  echo "Local tests complete; these do not verify distributed networking."
fi
if [[ "$choice" == 2 || "$choice" == 3 ]]; then
  target="$HOME/.local/share/cockpit/qbitcoin"
  if [[ -e "$target" ]]; then
    echo "Existing Cockpit plugin at $target; not overwriting. See cockpit/README.md."
  else
    mkdir -p "$target"
    cp cockpit/qbitcoin/manifest.json cockpit/qbitcoin/index.html cockpit/qbitcoin/qbitcoin.js "$target/"
    echo "Cockpit plugin files copied for current user. Cockpit itself must already be installed."
  fi
fi
echo "Finished. Read START_HERE.md and cockpit/README.md."
echo "No firewall changes, DNS changes, background services or real rewards."
