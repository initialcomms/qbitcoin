# QBitcoin 1.0.4 — Household-first AI compute and heat reuse (design specification)

Status: proposal / architecture document only. No live marketplace, token economy, earnings, or Home Assistant integration is implemented by this document.

## Mission
Sell useful, verifiable AI/compute services to customers and distribute eligible work to ordinary people's Linux computers, prioritising households and useful heat reuse over industrial mining.

## Participant classes and proposed reward policy
- Household: baseline 100% of the standard verified-work reward rate.
- Commercial data centre: 1% of the household rate for equivalent eligible work, subject to enforceable classification.
- Core network provider: separate, transparent compensation for independently measured essential services (routing, uptime, verification, storage), with capped authority, periodic community review and no automatic privileges from token ownership.
- A small Intel NUC or CPU-only computer must be eligible for appropriate workloads, not just high-end GPUs.
- Rewards are contingent on actual customer revenue and verifiable useful work. No guaranteed yield or token price.

**Open research risk:** IP addresses, IPv6 allocations, self-declared locations, and GPU counts cannot prove household status. Anti-Sybil verification must avoid invasive identity collection; until robust verification exists, do not advertise the 100%/1% differential as enforceable.

## Customer-to-household workflow
1. Customer purchases a defined service (e.g., AI inference or batch compute) with a quoted price, service level and privacy terms.
2. Scheduler matches hardware, memory, latency, bandwidth, reliability and data-handling requirements to authorised nodes.
3. Node accepts only sandboxed, permitted workloads over authenticated encrypted channels; confidential business data stays on explicitly authorised infrastructure.
4. Verification/accounting records work units, quality, costs and contributor payouts.
5. Marketplace fees, core infrastructure payments, contributor rewards and community/charity allocations are transparently accounted for; proposed splits require modelling and governance approval.

## Home Assistant and heating
- Opt-in controls: desired room temperature, power cap, quiet hours, solar surplus, tariff window, pause/stop and safety limits.
- Telemetry: wall-plug kWh, GPU/CPU temperature, room temperature, task completion, estimated revenue, hardware depreciation and electricity cost.
- Dispatch only if permitted by user and safe. Prefer useful heat when room temperature is below target; stop on overheating or connectivity issues.
- Nearly all electricity consumed by indoor computing becomes indoor heat, but this does not make it cheaper than resistance heating; compare with heat pumps and other heating sources where relevant.
- Revenue and avoided heating cost must not be double-counted. Solar self-consumption has an opportunity cost when export payments are available.
- Home Assistant is a monitoring/orchestration integration, **not** a substitute for independent thermal/electrical safety controls.

## Pilot acceptance criteria
- 2–4 Ubuntu computers on a trusted LAN; use existing mTLS prototype.
- Run a genuine non-sensitive CPU/GPU batch workload with reproducible results and measured throughput.
- Record wall power, room temperature and compute completion over repeatable sessions; compare against a conventional heater.
- Demonstrate opt-in Home Assistant pause/resume and thermal thresholds only after a safe integration exists.
- Test one node moving between networks using a private tunnel (e.g. WireGuard/Tailscale) with explicit network-owner permission; no public exposure of lab coordinator.
- Produce a transparent economics worksheet using actual customer demand and costs before claiming income.

## Governance and safeguards
- Contributors can vote on feature priorities and allocation of real charitable funds; governance needs Sybil resistance and safeguards against wealthy capture.
- Early-contributor bonus may decay over time, funded only from explicitly designated actual service revenue, not assumed exchange purchases.
- Security review required before processing untrusted code, public traffic, real money or confidential data.
- No weapon-related workloads under the project's proposed acceptable-use policy; enforceable policy and appeals process needed.

## Implementation order
1. Benchmark Ubuntu nodes and usable AI workloads.
2. Add safe metering and Home Assistant adapter.
3. Prototype scheduler with workload verification and privacy boundaries.
4. Simulate billing and reward accounting with test credits only.
5. Research household classification, anti-Sybil economics and legal/regulatory requirements.
6. Run controlled paid pilot only after security, customer contracts and compliance are addressed.

Version policy: incremental 1.0.x updates; 1.1.0 for meaningful compatible features; 2.0.0 only for a major breaking architecture change.
