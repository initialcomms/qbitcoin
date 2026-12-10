# QBitcoin 1.0.5 — People-first distributed AI computing and useful heat

**Status:** Early-stage design proposal. The marketplace, payments, token rewards and Home Assistant integration are not yet implemented or proven profitable.

## Mission
Build a decentralised network where individuals, small businesses and organisations can contribute computing power from **any suitable building** — homes, offices, workshops, community spaces and more — to deliver paid AI and other useful computing services. Reuse the resulting heat where it is needed, rather than concentrating all computing in large data centres.

## Participation and proposed rewards
- Small, independent contributors using CPUs, Intel NUCs or GPUs receive the proposed **100% standard verified-work reward rate**, regardless of whether their equipment is in a home or workplace.
- Commercial-scale data centres receive a proposed **1% of that standard rate** for equivalent work, except separately compensated essential core-network services.
- Core providers can be paid transparently for measured routing, storage, uptime, security and verification services, subject to community oversight and limits.
- These are **proposed economic rules**, not implemented guarantees. Verifying independent contributors without invasive identity checks or allowing large operators to split into fake small nodes remains unsolved.
- Rewards depend on real customer payments for verified work; no token price, income or profit is guaranteed.

## Paid computing service
Customers purchase defined AI inference, batch processing or other permitted computing services. A scheduler matches jobs to suitable Ubuntu/Linux nodes according to GPU/CPU capability, RAM, bandwidth, latency, availability, privacy and cost. Workloads must be sandboxed and authenticated. Sensitive data requires explicit protections and authorised infrastructure.

## Heating and Home Assistant
Computing equipment consumes electricity and releases nearly all of it as heat indoors. Opt-in Home Assistant controls could use room temperature, solar surplus, tariff prices, power limits, quiet hours and thermal readings to decide when to compute in a home, office, workshop or other heated building.

Heat reuse is not automatically cheaper than electric resistance heating, and may be less efficient than a heat pump. Calculate electricity costs, forgone solar export, actual computing income and equipment depreciation without double-counting savings. Independent electrical and thermal protections are essential.

## Open Compute Riser — hardware research
Explore an open-source Linux-capable PCIe host module attached to one GPU, with network connectivity, drivers and Home Assistant integration. First test ordinary off-the-shelf Linux hardware and GPU compatibility before designing custom risers. ARM driver support, PCIe bandwidth, power distribution and electrical safety need validation. The design should remain useful beyond QBitcoin.

## Pilot
1. Test two to four Ubuntu nodes with non-sensitive, reproducible CPU/GPU workloads on a trusted local network.
2. Measure wall-plug power, heat, throughput, reliability and job verification.
3. Prototype opt-in Home Assistant telemetry and safe pause/resume.
4. Move a node between permitted networks using a private tunnel and existing certificate-based authentication.
5. Simulate customer billing and contributor accounting using test credits only.
6. Validate real customer demand, security, compliance and net economics before accepting payments or claiming income.

## Governance
Aim for broad participation by individuals and small organisations. Provide accountable, time-limited core-provider roles and community input. Investigate Sybil resistance, fair rewards and privacy before enforcing participant categories. Prohibit weapon-related workloads under a documented acceptable-use policy with an appeal process.

This document replaces the narrower building-type framing of the 1.0.4 proposal. Version 1.0.5 is a **documentation update**, not a completed software release.
