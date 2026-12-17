#!/usr/bin/env bash
set -Eeuo pipefail
# QBitcoin development host bootstrap. Does NOT start a coordinator or expose services.
if [[ ${EUID} -ne 0 ]]; then echo "Run with sudo on Ubuntu 24.04"; exit 1; fi
if ! grep -q '^ID=ubuntu' /etc/os-release; then echo "Ubuntu required"; exit 1; fi
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y ca-certificates curl git python3 python3-venv python3-pip cockpit ufw
install -d -m 0755 /opt/qbitcoin
if [[ ! -d /opt/qbitcoin/.git ]]; then
  git clone https://github.com/initialcomms/qbitcoin.git /opt/qbitcoin
else
  echo "Existing /opt/qbitcoin checkout preserved; update manually."
fi
echo "QBitcoin source: /opt/qbitcoin"
echo "Cockpit is installed but NOT enabled or opened to the internet by this script."
echo "No Genesis keys, coordinator, AI model, or Home Assistant have been configured."
echo "Read deploy/ubuntu/README.md before enabling any service."
