# QBitcoin 1.0.2 — LAN node demonstration

This is an **actual multi-computer networking proof of concept**, not a blockchain, cryptocurrency miner, AI inference cluster, or revenue system. Multiple Linux computers connect to a Python coordinator, register, request small SHA-256 computation tasks, submit results and receive verification. The computation is deliberately tiny; this demonstrates communication and task accounting, **not useful AI compute or pooled GPU performance**.

Requirements: Python 3.9+ and a trusted local network. No packages to install.

## Run on coordinator computer

Generate a secret token using `python3 -c "import secrets; print(secrets.token_urlsafe(24))"`.

Start the coordinator on the trusted LAN (replace TOKEN with the generated token):

```bash
python3 network/coordinator.py --host 0.0.0.0 --port 8765 --token TOKEN
```

Find its local IP with `hostname -I`. Allow TCP port 8765 only from trusted LAN hosts in your firewall.

## Run on each other Linux computer

Clone the same repo and run, replacing the coordinator IP and TOKEN:

```bash
python3 network/node.py --server http://192.168.1.10:8765 --token TOKEN --name workshop-pc-1 --jobs 20
```

Choose a different `--name` for each machine. Repeat on three or four PCs. To inspect registered nodes and verified tasks:

```bash
curl -H "X-QBitcoin-Token: TOKEN" http://192.168.1.10:8765/status
```

## Safety and limitations

**Do not port-forward this server, expose it to the public internet, or use sensitive tokens or data.** HTTP traffic, including the demo token, is unencrypted. This demo has no TLS, identity management, rate limiting, durable storage, task leasing, recovery, production-grade verification, or security audit. Coordinator state is lost on restart. Only use on a trusted isolated LAN. A compromised node can impersonate others using the shared token.

The simple Mine/Wallet/Vote browser demo is currently separate from these scripts. A real start/stop UI, GPU/AI workloads, encrypted networking, workload isolation, and rewards are future work. This is a developer proof of concept, not production software.
