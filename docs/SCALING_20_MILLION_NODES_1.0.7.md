# QBitcoin 1.0.7 — Scaling toward 20 million participants

**Status:** Design proposal, not implemented or proven at this scale.

## Objective
Explore how a people-first distributed compute marketplace could support up to 20 million registered participants across homes, offices, workshops and other buildings without requiring every node to communicate with every other node.

## Architecture proposal
- Divide coordination into regional or logical shards with multiple independently operated coordinators. No single permanent coordinator or data centre should be required.
- Use discovery/bootstrap services and peer identities, with bounded fan-out and locality-aware routing. Nodes contact a small number of appropriate peers/coordinators rather than broadcasting to millions.
- Keep routine messages compact and versioned, as proposed in v1.0.6; transfer model files, inputs and results separately via authenticated, resumable, content-hashed channels.
- Use leases, heartbeats with adaptive intervals, queues, backpressure, idempotent job IDs and retries to tolerate offline and intermittently connected contributors.
- Track coordinator capacity, availability, regional failures and fair work allocation. Prevent a coordinator from controlling participant rewards unilaterally.
- Encrypt and authenticate connections; use sandboxed workloads, access controls, rate limits and anti-abuse protections. Participant-category verification and Sybil resistance remain open research problems.
- Home Assistant opt-in policies decide whether each contributor accepts work based on heat demand, tariffs, solar generation, temperature and safe operating limits.
- Keep the v1.0.5 proposal of standard rates for small independent contributors and 1% rates for commercial data centres as an **unimplemented policy**, with accountable, separately compensated essential infrastructure.

## Scale illustration (not a performance claim)
At 20 million simultaneously connected nodes, one 100-byte heartbeat per node every 60 seconds is approximately 33.3 MB/s of raw payload across the network, before transport, encryption, retries and replication overhead. Concentrating all heartbeats on one service would be undesirable; distribute them across coordinators. Actual network demand depends on online fraction, message frequency and job traffic.

## Validation gates
1. Benchmark 3–4 Ubuntu nodes and measure wire bytes, throughput, job correctness and recovery.
2. Load-test 1,000 simulated nodes; then 10,000 and 100,000 under representative churn.
3. Test shard failures, coordinator compromise, recovery and uneven regional demand.
4. Model 1 million and 20 million participants from measured resource requirements; do not claim support without real tests.
5. Validate demand for paid AI work, energy economics and governance independently of scalability.

## Scope
This document extends the v1.0.6 compact-communications proposal. No 20-million-node network, payments, rewards or production AI marketplace is deployed.
