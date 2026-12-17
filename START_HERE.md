# Start here — QBitcoin early tester (Ubuntu)

**Welcome.** You do not need to understand GitHub to try the current prototype.

> **Important:** QBitcoin is experimental. There is **no live node registration, public mining, token rewards or guaranteed payout**. Do not send money, wallet seed phrases, passwords, identity documents or private keys to anyone claiming to register you.

## Step 1 — Get the files

Click **[Download QBitcoin ZIP](https://github.com/initialcomms/qbitcoin/archive/refs/heads/main.zip)**.

On Ubuntu, open your Downloads folder, right-click the ZIP and choose **Extract Here**. Open the extracted `qbitcoin-main` folder.

## Step 2 — Try the local reward simulator

Inside that folder, right-click empty space and choose **Open in Terminal** (or open Terminal and navigate to the folder).

Copy and paste:

```bash
python3 -m rewards.simulator
```

This displays **sample points**, not real coins or earnings. It does not join a network or use your computer to mine.

## Step 3 — Optional: try Gunkai's voice assistant

Follow the [beginner's voice guide](docs/GUNKAI_VOICE_BEGINNERS_GUIDE.md). This requires additional software and setup; it is not yet one-click.

## Step 4 — Tell us how it went

Use [GitHub Issues](https://github.com/initialcomms/qbitcoin/issues/new) to report a problem or ask a question. GitHub will ask you to create a free GitHub account if you do not already have one. **This is feedback, not network signup.** Do not publish private personal information in an issue.

## For invited four-machine testers

The coordinator-to-worker network, cryptographic authentication, secure registration and rewards ledger are **not yet connected**. Do not open router ports or expose prototype services to the internet. Wait for an explicitly tested installer and invitation procedure.

## What a real easy signup should eventually look like

1. Open an official QBitcoin website and read the project and privacy information.
2. Click **Join test network** and accept the test terms.
3. Download a signed installer for Ubuntu.
4. Install it, verify the publisher, and approve a locally generated node identity.
5. Connect through an authenticated encrypted channel; see node status and **test points** in Cockpit.

Those five steps describe the **planned** user experience, not a currently available signup service.
