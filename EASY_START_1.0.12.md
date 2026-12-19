# QBitcoin v1.0.12 — Easy start and network roadmap

**Current status:** experimental prototype, not a live AI worker network, cryptocurrency, DNS service, or earning opportunity.

## Ubuntu: one command for early testing

Open Terminal on Ubuntu and paste this **single line**:

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/initialcomms/qbitcoin/main/deploy/ubuntu/quickstart_1.0.12.sh)
```

**Security note:** this downloads and runs a script from GitHub. Review [the script](deploy/ubuntu/quickstart_1.0.12.sh) first; use it only if you trust this repository. If curl is unavailable, download the repository ZIP and run the script locally.

The menu offers **local demo/tests**, **Cockpit UI files**, or **both**. It uses an existing `~/qbitcoin` Git checkout without deleting or automatically updating it, and does not touch `/opt/qbitcoin`. The Cockpit UI requires Cockpit to be installed separately and has not yet been verified on a live host. It does not install an AI worker or start a master.

[Download ZIP](https://github.com/initialcomms/qbitcoin/archive/refs/heads/main.zip) · [Start Here](START_HERE.md) · [Cockpit guide](cockpit/README.md) · [Report a problem](https://github.com/initialcomms/qbitcoin/issues/new)

## Proposed next milestones (not implemented)

1. **Installer:** signed, reviewed, idempotent setup for Master, AI Worker, or Both; secure enrollment and rollback.
2. **Collaborative AI:** independently sandboxed agents for planning, coding, research and verification, communicating via an authenticated coordinator; resource quotas and user consent.
3. **Reward accounting:** test-only points for verified useful work, not number of agents; abuse prevention.
4. **DNS and pioneer nodes:** start with ordinary DNS and a few separately funded pioneer discovery nodes (DigitalOcean, Google Cloud and Amazon AWS are proposed independent pioneer hosts; Rackspace is an optional alternative. These are planning choices, not deployed infrastructure); AI workers may propose changes, but an audited policy controller approves and can roll back changes. No DNS credentials in agents.
5. **Geographic resilience:** opt-in, privacy-preserving region-level network health; small capped simulated bonuses for independently verified useful coverage, not simply distant IP addresses.
6. **Cockpit:** network status, worker conversations, tasks, resource limits, DNS health, and test reward history.

Do not port-forward experimental services, upload secrets or assume any earnings. Real public deployment requires security, privacy and regulatory review.
