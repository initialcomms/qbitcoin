# QBitcoin 1.0.8 — Practical architecture for nine million participants

**Status:** Proposed architecture only. Nine million participants are a capacity-planning target, not demonstrated throughput or active users.

## Design principle
Support nine million registered people and organisations, with potentially much fewer simultaneous online compute nodes. Homes, offices, workshops and other suitable buildings are equal deployment settings. Customers buy useful AI compute; participants opt in to supply CPU/GPU resources and reuse heat where beneficial. Avoid wasteful computation purely to generate rewards.

## Network layers
1. **Identity and onboarding:** Signed node identities, rotating credentials, optional organisation accounts, revocation, abuse limits and privacy-preserving eligibility checks. Do not assume one account equals one unique person.
2. **Regional discovery and coordination:** Multiple independently operated coordinators per region/logical shard; directory maps nodes to suitable coordinators. Bound each node to a few peers. Replicate shard state, avoid any one coordinator controlling payouts, and fail over between operators.
3. **Work marketplace:** Customers submit authenticated jobs, budget, region, privacy and hardware requirements. Scheduler matches available hardware, thermal/energy policies and deadlines. Leases, idempotent job IDs, retries and checkpointing handle churn.
4. **Data plane:** Transfer large models, inputs and outputs separately from small control messages, using resumable encrypted transfers, hashes and explicit data retention policies. Never put private business data on untrusted nodes without an appropriate confidential-computing design and risk assessment.
5. **Verification and settlement:** Check work using reproducible tasks, sampling, redundant execution or application-specific validation. Meter actual useful work. Maintain auditable accounting; real payments, custody, token economics and regulatory requirements need separate design and review.
6. **Local policy:** Optional Home Assistant interface for electricity price, solar, heating need, GPU temperature, user override and safe shutdown. Heat is a potential benefit, not free energy; measured economics must include foregone export revenue and equipment wear.

## Nine-million scale sizing (illustrative assumptions, not benchmarks)
- 9,000,000 registered participants, 20% simultaneously connected = **1,800,000 online nodes**.
- If each online node sends a **100-byte** heartbeat every **60 seconds**, raw network-wide heartbeat payload is **3 MB/s** (about **259 GB/day**), excluding framing, TLS, acknowledgements, retries, replication and job traffic.
- With **100 logical shards**, average online membership is **18,000 nodes/shard**, but real-world imbalance requires headroom and rebalancing.
- If all 9 million connect at once, the same heartbeat assumption becomes **15 MB/s** raw payload, not a single-server target.
- Control-plane bandwidth is not the dominant unknown: model downloads, inference throughput, customer demand, node churn and security could dominate.

## Proposed protocol
Versioned binary envelopes for job IDs, node state, leases, acknowledgements and errors; aim for small routine messages without imposing a universal 1,400-byte ceiling. Use authenticated encrypted transport (e.g. TLS 1.3/QUIC) and established cryptography. Compression only when measured beneficial; protect against decompression bombs and replay. Audio modems, RS-232 and CAN are not appropriate for internet-scale node coordination.

## Resilience and trust
- Multi-operator regional shards, replicated durable queues, health checks, load shedding and disaster recovery.
- Rate limits, signed workloads, isolation, supply-chain verification, least-privilege secrets and incident response.
- Sybil resistance, collusion-resistant verification, privacy, reward manipulation and jurisdictional compliance are unresolved design risks.
- A proposed reduced commercial data-centre reward rate is a policy hypothesis, not a technically enforceable or economically validated rule.

## Incremental validation gates
1. **3–4 real Linux nodes:** benchmark inference, watt-hours/job, heat, packet sizes, and offline recovery.
2. **1,000 simulated nodes:** test scheduling, authentication, lease expiry and observability.
3. **10,000 and 100,000 simulated nodes:** test churn, coordinator failure, shard balancing and cost.
4. **1 million simulated registrations and representative online concurrency:** measure database, queues and identity services.
5. **Nine-million model and staged deployment:** extrapolate only from measured throughput; prove SLOs under realistic geographic distribution before claiming readiness.

## Acceptance metrics to define before implementation
Job success and verified completion rates; p95 scheduling latency; failover recovery time; bytes per node per day; cost per 1,000 online nodes; fraud rate; energy cost and useful heat per completed job; revenue from real customers. Publish benchmark scripts and methodology.

**This release is documentation, not a working nine-million-user deployment, token system or guaranteed revenue source.**
