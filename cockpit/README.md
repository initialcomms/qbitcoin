# QBitcoin extension for Cockpit for Linux (prototype)

This directory contains a **real, installable, read-only Cockpit extension**, not just a design specification. It adds a QBitcoin navigation entry to the existing Cockpit web interface. It checks whether a local `qbitcoin.service` systemd unit exists and reports its state. The other cards explicitly say **Not connected**; there is no fabricated live compute, power, heat or reward data.

## Install on a Linux host with Cockpit already installed

From a checkout of this repository, as the Linux user who logs in to Cockpit:

```sh
mkdir -p ~/.local/share/cockpit/qbitcoin
cp cockpit/qbitcoin/{manifest.json,index.html,qbitcoin.js} ~/.local/share/cockpit/qbitcoin/
```

Log out of Cockpit and log in again (or reload the Cockpit page) and open **QBitcoin** in the navigation. On a typical installation Cockpit is reached at `https://HOST:9090`. Keep Cockpit behind trusted network access; do not open it to the public internet.

For system-wide installation, an administrator may instead copy the three files to `/usr/local/share/cockpit/qbitcoin/` (the exact package lookup paths depend on distribution). The per-user path above avoids elevated installation.

## What it does / does not do

- **Does:** load inside Cockpit, provide responsive status cards, refresh and query `systemctl show qbitcoin.service` without privilege elevation.
- **Does not:** install a QBitcoin worker, create a systemd unit, control GPUs, schedule work, integrate Home Assistant, implement a wallet or produce earnings.
- If the worker service has a different unit name, the current status card will show **Not installed** even if a Python demo exists.
- The UI requires a supported Cockpit installation and browser; this code has **not yet been tested on a real Linux host**.

## Next integration step

Connect the cards to a defined, authenticated, read-only worker status endpoint, then add permission-checked controls and tests. Do not expose unrestricted shell execution or worker secrets to the browser.
