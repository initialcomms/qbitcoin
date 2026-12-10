# QBitcoin 1.0.12 — Adaptive Network Communication (design proposal)

Status: **proposed architecture; not implemented or benchmarked**. Builds on 1.0.11 Cockpit for Linux integration.

## Goal
Coordinate up to nine million registered participants without requiring every node to communicate with every other node. Scale claims are targets, not measured capacity.

## Design
1. **Bounded peer connections:** each node maintains a small, configurable peer set (initial experiment: 8–16) using a structured peer-discovery overlay; avoid all-to-all broadcasting.
2. **Compact versioned binary messages:** type, protocol version, message ID, timestamp/expiry, sender identity, payload length, payload and authentication. Benchmark typical coordination payloads of 64–256 bytes; do not impose arbitrary size limits on cryptographic signatures.
3. **Change-only updates:** transmit deltas and content hashes when safe; periodically reconcile full state to repair missed updates.
4. **Adaptive transport:** measure latency, loss, congestion and bandwidth. Prioritise control traffic; use encrypted authenticated connections and backpressure. Prefer existing proven transport/security libraries rather than custom cryptography.
5. **Separate data plane:** exchange job announcements and references through the overlay; transfer model weights, datasets and results over independently throttled, verified bulk channels.
6. **Locality-aware scheduling:** prefer suitable nearby/low-latency nodes when possible, without sacrificing reliability, fairness or resource requirements.
7. **Failure handling:** peer churn, retries with exponential backoff, deduplication, bounded queues, timeouts, and partition recovery.
8. **Safety and privacy:** signed identities, replay protection, rate limits, abuse resistance, and minimal metadata exposure. Do not equate compression or small packets with security.
9. **Cockpit integration:** expose peer count, bytes transferred, message latency, queue depth, job throughput and power usage in the existing Cockpit for Linux QBitcoin plugin, once implemented.

## Scale assumptions
At 9,000,000 registered users and 20% concurrent participation, plan for 1,800,000 online nodes. This is a modelling scenario only. A 128-byte payload is 1,024 bits, but real traffic includes headers, authentication, retransmissions and peer forwarding. Network capacity and latency must be measured, not inferred from payload size.

## Implementation milestones
- Prototype two nodes with authenticated compact messages, framing, replay protection and benchmarks.
- Simulate 100, 1,000 and 10,000 nodes with varying churn, packet loss and topology.
- Measure bandwidth per node, p50/p95/p99 propagation latency, CPU, memory, power, and recovery after partitions.
- Validate workload distribution and security before expanding test scale.

## Acceptance criteria for prototype
No unbounded broadcast loops; malformed messages rejected; duplicate messages handled; offline peers recover; metrics visible in tests. No claim of nine-million-node support until independently reproduced load tests.

This document describes an engineering direction, not a production release.
