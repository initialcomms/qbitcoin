# QBitcoin

Linux-first experimental distributed computing, AI and heat reuse project.

## Existing experimental prototype
The local Python/SQLite scheduler matches manually declared hardware capacity, retries expired job leases and verifies a deterministic hash workload with one demo credit per completed job. The energy engine estimates marginal electricity cost, foregone solar exports, avoided gas heating and hypothetical compute revenue. Credits have no monetary value. This is not a cryptocurrency, production network, or equipment safety controller.

## People-first AI marketplace — proposed v1.0.5
See [the v1.0.5 architecture and pilot specification](docs/PEOPLE_FIRST_AI_MARKETPLACE_1.0.5.md). Individuals and small organisations can contribute computing from homes, offices, workshops or other suitable buildings. The proposal covers paid AI computing, useful heat reuse, Home Assistant orchestration, full standard rewards for small contributors and a proposed 1% rate for commercial data centres, with separate compensation for essential core infrastructure. **This is a design proposal, not a functioning marketplace or guaranteed income.**

## Open node communication — proposed v1.0.6
See [v1.0.6 compact secure node communication](docs/OPEN_NODE_COMMUNICATION_1.0.6.md). This proposes small versioned binary messages, authenticated encrypted connections, and measurements against JSON. **This is documentation, not an implemented network protocol.**

## Scaling architecture — proposed v1.0.7
See [v1.0.7 scaling toward 20 million participants](docs/SCALING_20_MILLION_NODES_1.0.7.md). Proposed distributed coordination, compact control traffic, bounded peer connections, job recovery and staged load testing. **Twenty-million-node scalability is a target, not a demonstrated capability.**

## Nine-million-participant architecture — proposed v1.0.8
See [v1.0.8 practical design for nine million participants](docs/NINE_MILLION_PARTICIPANTS_1.0.8.md). This refines coordination, shard sizing, useful-work verification, data transfer, safety and staged validation using illustrative concurrency assumptions. **Nine million is a planning target, not a tested capacity.**

## Mobile-first interface — proposed v1.0.9
See [v1.0.9 iPhone-inspired UI design](docs/IOS_STYLE_UI_1.0.9.md). A polished responsive dashboard for compute, heating, wallet, network and settings across suitable buildings. **This is a UI design specification, not a released app or working wallet.**

## Cockpit UI refinement — proposed v1.0.10
See [v1.0.10 QBitcoin Cockpit UI improvement](docs/COCKPIT_UI_IMPROVEMENT_1.0.10.md). An incremental refinement of the mobile-first dashboard, bringing compute, energy, heat, rewards and network status into one control centre with proposed operating modes. **Design only; controls are not implemented.**

## Cockpit for Linux integration — proposed v1.0.11
See [v1.0.11 integration with existing Cockpit for Linux](docs/COCKPIT_LINUX_INTEGRATION_1.0.11.md). **Clarification:** Cockpit is the existing open-source Linux administration interface; QBitcoin aims to appear inside it as an extension, not to replace it with a separate product. **This integration is planned, not implemented.**

## Experimental Cockpit for Linux plugin
A [read-only, installable Cockpit extension](cockpit/README.md) is now in the repository at [`cockpit/qbitcoin/`](cockpit/qbitcoin/). It displays local `qbitcoin.service` status and clearly marks other metrics as not connected. **Not yet tested on a real Linux host; not a working compute controller or wallet.**

## Roadmap
1. Energy profitability and measured dispatch.
2. Hardware-aware scheduling and authenticated workers.
3. Job recovery and resilient coordination.
4. Verification of useful AI work and storage.
5. Installer and wallet.
6. Audited post-quantum cryptography (ML-KEM and ML-DSA evaluation).
7. Federated learning.
8. Public, licensed result cache.
9. Offline local AI.
10. LAN model partitioning experiments.

Home Assistant integration, industrial heat reuse, private business workloads, charity access and peaceful-use governance are planned. Do not expose experimental services publicly or use confidential data. No financial returns are promised.

Initial pilot: 3–4 existing Linux machines, non-sensitive workloads, measured power and inference benchmarks. Python 3.10+.

Run `python3 demo.py` and `python3 -m unittest -v test_engine.py` once the core files are present.
