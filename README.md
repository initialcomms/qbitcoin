# QBitcoin

Linux-first experimental distributed computing, AI and heat reuse project.

## Existing experimental prototype
The local Python/SQLite scheduler matches manually declared hardware capacity, retries expired job leases and verifies a deterministic hash workload with one demo credit per completed job. The energy engine estimates marginal electricity cost, foregone solar exports, avoided gas heating and hypothetical compute revenue. Credits have no monetary value. This is not a cryptocurrency, production network, or equipment safety controller.

## People-first AI marketplace — proposed v1.0.4
See [the v1.0.4 architecture and pilot specification](docs/HOUSEHOLD_AI_MARKETPLACE_1.0.4.md). This documents priority for small, independent contributors, a proposed 1% data-centre rate, separately compensated core providers, paid AI compute services, Home Assistant-controlled heat reuse in homes, offices, workshops and other buildings and measurable pilot criteria. **It is a design proposal, not a functioning marketplace or guaranteed income.**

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
