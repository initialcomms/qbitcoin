# QBitcoin 1.0.13 — Planetary-scale architecture (20 billion identities)

**Status: speculative architecture, not implemented or validated.** This is an incremental design document, not proof of capacity. Twenty billion exceeds today's human population; interpret it as a long-term ceiling of people, devices and service identities, not 20 billion simultaneously active people.

## Core principle
No node talks to all others. Separate global identity and settlement from regional job coordination and bulk data transport. Preserve decentralisation by allowing independently operated regional coordinators and peer-to-peer fallback, with auditable protocols and no single mandatory operator.

## Scale budgets and mathematics
- 20,000,000,000 registered identities.
- Illustrative 1% concurrent: 200,000,000 active; 10%: 2,000,000,000 active. These are stress scenarios, not forecasts.
- At one 128-byte payload per active identity per minute, 2 billion active identities generate ~4.27 GB/s of **raw payload** globally, before authentication, routing, replication and network overhead; about 34.1 Gbit/s aggregate. At one message per second, ~256 GB/s raw payload and ~2.05 Tbit/s. Actual replicated traffic can be much larger.
- Even storing 100 bytes per identity requires 2 TB raw before indexing and replication; never require all nodes to store all identity records.
- Bound every node's memory, CPU, storage, bandwidth and number of peer connections independently of total registered identities.

## Proposed layers
1. **Identity:** verifiable cryptographic identities, rotation and recovery; privacy-preserving identifiers; anti-Sybil economics and abuse controls. Evaluate standardised post-quantum cryptography and its larger keys/signatures, rather than assuming 128-byte authenticated messages.
2. **Discovery:** hierarchical and distributed rendezvous directories with sharding, caching, TTLs, geographical redundancy, anti-eclipse defences and independently operated discovery.
3. **Coordination:** partition jobs by capability, latency and geography; queue-based scheduling, leases, bounded retries and idempotency; each worker talks to a small set of peers/coordinators.
4. **Transport:** versioned compact envelopes for common control messages, compression only when net beneficial, delta updates with periodic reconciliation; authenticated encrypted connections, backpressure, congestion control and rate limiting.
5. **Bulk compute and AI:** content-addressed, integrity-verified datasets and models transferred out of band; job result validation and privacy policies; no requirement to synchronise all AI model state across all nodes.
6. **Rewards and settlement:** off-chain accounting or batched settlement with verifiable proofs, dispute resolution, fraud controls and clearly specified trust assumptions. Global consensus on every compute event is infeasible.
7. **Operations:** regionally distributed observability, fault isolation, rolling protocol upgrades, capacity planning, disaster recovery and power/heat-aware scheduling.
8. **Cockpit for Linux:** expose local peer health, job throughput, energy use, earnings estimates and alerts through the existing Cockpit plugin; no promise of functionality until implemented.

## Security and governance
Threat model DDoS, Sybil identities, compromised workers, false results, colluding coordinators, metadata leakage, model poisoning and partition attacks. Require independent audits and explicit regulatory review for token/reward mechanisms. No claim of being quantum-proof.

## Staged validation
- Functional prototype: 2–100 nodes.
- Simulations: 1,000; 10,000; 100,000 nodes with realistic churn, packet loss, varied bandwidth and regional outages.
- Regional pilots with opt-in real hardware, then multi-region stress tests.
- Model 200 million and 2 billion concurrent identities using sampled and analytical traffic models before any capacity claim.
- Publish reproducible p50/p95/p99 latencies, bytes/node/day, message amplification, CPU/RAM per node, costs, failure recovery, security findings and job correctness.

## Non-goals and honesty
This document does not provide an implementation or demonstrate support for 20 billion identities. A single software version cannot eliminate the need for incremental tests, migration and future changes. It defines one coherent long-term architectural target, with milestones rather than unsupported scale promises.
