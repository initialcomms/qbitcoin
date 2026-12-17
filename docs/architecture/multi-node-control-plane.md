# QBitcoin multi-node control plane (design proposal)

Status: proposal, not deployed. Target: 1.x incremental releases.

## Goals
- Small, replaceable coordinator nodes on any approved compatible host: self-hosted, Hyper-V VM, DigitalOcean or another provider.
- Independently operated Ubuntu worker nodes over IPv6 (IPv4 fallback).
- Useful compute and specialist AI jobs with verifiable results, not fabricated monetary rewards.
- Minimize centralization: coordinator hosting is not blockchain consensus.

## Components
1. **Ingress/API**: HTTPS endpoint, authentication, rate limiting, job submission and Cockpit read-only observability.
2. **Coordinator replicas**: stateless containers for scheduling, admission, worker registration and lease management. Start with two replicas; three availability zones/regions only when justified.
3. **Durable database**: PostgreSQL for node registry, jobs, leases, audit trail and job status. Use a managed HA offering or tested failover, never independent writable databases.
4. **Queue**: PostgreSQL-backed job leasing for initial prototype; add dedicated queue only when load justifies it. Idempotent job IDs, retry limits, expiration and dead-letter handling.
5. **Worker agents**: outbound-only mutually authenticated TLS connections or secure overlay; signed identities, per-node authorization, periodic heartbeat and capacity reporting.
6. **AI services**: Ollama remains local to participating nodes. Coordinator schedules whole inference jobs first; splitting one model across nodes is separate future work.
7. **Cockpit**: network health, job lifecycle, node status, operator-approved test submissions and audit logs.

## Job lifecycle
Client submits job with idempotency key -> API validates -> durable queue -> coordinator leases to eligible worker -> worker acknowledges -> worker computes -> signed result/proof submitted -> verification policy -> result stored and lease closed. Expired leases are retried safely. Rewards are demonstration credits until independently verified accounting exists.

## Security and privacy
- Never expose Ollama or unauthenticated worker APIs to public IPv6.
- Enforce TLS, worker identity enrollment/revocation, signed short-lived credentials, least privilege, request limits and audit logs.
- Keep private documents local unless explicit per-job consent to transfer; prohibit arbitrary remote shell commands and untrusted executable payloads.
- Separate volunteer worker resources from control-plane secrets and databases.
- Add safeguards against Sybil identities, forged computation, duplicate reward claims and compromised coordinators before any economic launch.

## Deployment phases
1. **Local prototype**: one coordinator, PostgreSQL and two Ubuntu workers on a private network; authenticated IPv6 job exchange.
2. **Resilience**: two stateless coordinators behind load balancer, shared durable store, simulated failure and lease recovery.
3. **Provider-independent pilot**: containerized coordinators on any approved host with a reachable public endpoint or secure overlay, durable storage, metrics, backups, budget alarms, infrastructure-as-code and controlled worker enrollment. DigitalOcean is an optional provider, not a dependency.
4. **Scale-out**: horizontal autoscaling from queue depth/latency, multiple fault domains, disaster recovery exercises and independent hosting providers.
5. **Governance**: transparent donation accounting, funding controls and independent network governance; never equate donation-funded server ownership with consensus authority.

## Acceptance tests
- Worker enrollment and revocation work over IPv6.
- Losing one coordinator does not lose an acknowledged job.
- Duplicate delivery cannot mint duplicate credits.
- Network partitions, invalid results and worker timeouts are handled.
- No public unauthenticated endpoints or leaked user data.

This document is architecture only; it does not claim that networking, consensus, monetary rewards, or DigitalOcean deployment is operational.

## Addressing and discovery
- Operators may use a static public IPv4 address or global IPv6 address, or a stable DNS hostname resolving to a correctly routed endpoint. A private fixed LAN address alone does not make a node reachable over the internet; CGNAT may prevent direct ingress.
- Prefer a stable hostname and certificate-validated TLS endpoint so hosting providers and IP addresses can change without reconfiguring every worker.
- DNS A/AAAA records can point to self-hosted or cloud endpoints. Dynamic DNS or a secured reverse tunnel/overlay may be appropriate if public addressing changes; these are deployment options, not implemented features.
- Worker enrollment must verify coordinator identity; no trust-on-first-use of arbitrary IPs and no disabled TLS validation.
- Local worker nodes continue to make outbound authenticated connections. Never expose Cockpit or Ollama directly to the internet.
