# QBitcoin

**[v1.0.14 — QBitcoin compact worker-message prototype](docs/QBITCOIN_COMPACT_COMMUNICATION_1.0.14.md)** — local codec and tests; not yet a connected AI network.

**[v1.0.13 — PowerDNS setup guide for seven cloud providers](docs/POWERDNS_SEVEN_CLOUD_PIONEERS_1.0.13.md)** (planning and manual test steps; no servers deployed).

**New: [Easy Start v1.0.12 — Ubuntu test installer and network roadmap](EASY_START_1.0.12.md).** One-command local tests and optional Cockpit UI file installation; **not** a live AI worker or mining network.

Linux-first experimental distributed computing, AI and heat reuse project.

## Visual previews — concept designs

These are **illustrative UI mockups, not screenshots of a running QBitcoin node**. They contain no verified live telemetry or working invitation flow.

![QBitcoin Cockpit concept](docs/images/qbitcoin-cockpit-concept.svg)

![Join QBitcoin founding member concept](docs/images/qbitcoin-join-concept.svg)

The [founding-member installer work item](https://github.com/initialcomms/qbitcoin/issues/2) tracks implementation and testing. Share this repository as a preview only, not as a working installation link.

## Current state — start here
- **Python/SQLite demo:** experimental local scheduler, deterministic hash jobs and demo credits only. No real cryptocurrency or production network.
- **Cockpit for Linux extension:** initial source code is available in [cockpit/qbitcoin](cockpit/qbitcoin/) with [installation and troubleshooting instructions](cockpit/README.md). It adds a QBitcoin page inside the **existing open-source Cockpit Linux administration interface**. It currently queries the local `qbitcoin.service` systemd status; compute, heat, power and rewards are not connected.
- **Testing:** the extension has been committed but **has not been verified on a live Linux/Cockpit installation**. It does not install or run the worker.
- **Design:** the 1.0.9 and 1.0.10 mobile UI concepts are visual guidance. Version 1.0.11 clarifies integration into existing Cockpit, rather than creating another product called Cockpit.

## Quick start: Cockpit extension
Install Cockpit on a supported Linux host using your distribution's official instructions. Then clone this repository and follow [the plugin setup guide](cockpit/README.md). Cockpit commonly uses `https://HOST:9090`; restrict access to trusted users and networks. You can install the extension without installing the QBitcoin worker, but the worker status will say **Not installed**.

## Prototype limitations
The local Python/SQLite scheduler matches manually declared hardware capacity, retries expired job leases and verifies a deterministic hash workload with one demo credit per completed job. The energy engine estimates electricity cost, foregone solar export, avoided gas heating and hypothetical compute revenue. **Credits have no monetary value.** This is not a cryptocurrency, live AI marketplace, production network or equipment safety controller.

## Versioned design and development history
- [v1.0.5 — People-first AI marketplace](docs/PEOPLE_FIRST_AI_MARKETPLACE_1.0.5.md): suitable homes, offices, workshops and other buildings; proposed incentives, useful heat and charity support.
- [v1.0.6 — Compact secure node communication](docs/OPEN_NODE_COMMUNICATION_1.0.6.md): proposed binary messaging and authenticated encryption.
- [v1.0.7 — Scaling architecture](docs/SCALING_20_MILLION_NODES_1.0.7.md): 20-million-participant **target, not tested capacity**.
- [v1.0.8 — Nine-million-participant architecture](docs/NINE_MILLION_PARTICIPANTS_1.0.8.md): planning assumptions, **not demonstrated capacity**.
- [v1.0.9 — Mobile-first UI](docs/IOS_STYLE_UI_1.0.9.md): visual specification, not a released mobile app.
- [v1.0.10 — Cockpit-style UI refinement](docs/COCKPIT_UI_IMPROVEMENT_1.0.10.md): conceptual dashboard layout; **the name was clarified in 1.0.11**.
- [v1.0.11 — Integration with Cockpit for Linux](docs/COCKPIT_LINUX_INTEGRATION_1.0.11.md): integration plan and initial read-only extension code.

## Public network dashboard
- [Network status dashboard source](docs/index.html) and [setup/telemetry instructions](docs/NETWORK_DASHBOARD.md). The page currently shows **Awaiting verified live telemetry**; GitHub Pages needs enabling in repository settings and no telemetry collector is deployed. The new long-term target is 30 billion potential addresses, not unique people.

## Development priorities
1. Install and test the extension in a real Cockpit Linux session.
2. Define a stable local QBitcoin worker status API; display measured worker and job state.
3. Add authenticated and audited pause/resume controls, with safety limits.
4. Add opt-in energy, GPU, heat and Home Assistant telemetry.
5. Test packaging, accessibility, multiple Linux distributions and failure handling.
6. Continue useful AI workloads, verification, secure peer networking and economic modelling.

Future proposals also include private business workloads, post-quantum cryptography evaluation, federated learning, public licensed caches and offline AI. None should be mistaken for completed functionality.

## Running the existing demo
Where the repository includes the core demo files, use `python3 demo.py` and `python3 -m unittest -v test_engine.py`. This demo is separate from the Cockpit extension.

**Safety:** do not expose experimental services or Cockpit directly to the public internet; use trusted networks and access controls. Do not use confidential workloads or rely on demo credit values for financial decisions. No returns are promised.
