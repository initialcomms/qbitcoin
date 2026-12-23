# QBitcoin AI memory reward tiers — draft proposal (1.x)

Status: **proposed only**. No live network, issued QBit coins, or automatic payouts. This document does not change any existing reward calculation.

The goal is to favour nodes capable of running useful larger AI models without rewarding idle RAM or encouraging wasteful hardware purchases.

| Verified usable memory for an AI workload | Tier | Maximum proposed compute credit multiplier |
|---|---|---:|
| Under 8 GiB | Basic testing | 1.0x |
| 8–31 GiB | Standard | 1.0x |
| 32–79 GiB | Advanced | 1.25x |
| 80–159 GiB | Premium | 2.0x |
| 160 GiB and above | High-capacity | 3.0x |

## Safeguards

1. Credits accrue only for successfully completed, verified, useful jobs. No rewards merely for reporting memory or remaining online.
2. Report **GPU VRAM**, **system RAM**, and **actually allocatable memory** separately. Do not count VRAM and RAM as equivalent for scheduling or claim a single 80 GiB pool if it cannot run the job.
3. Benchmark real throughput, correctness, latency, and availability on representative workloads. Multipliers are ceilings, not automatic entitlements.
4. Consider useful energy efficiency (jobs per kWh), hardware constraints, and anti-sybil protections before launching rewards.
5. Keep entry-level participation possible; smaller nodes can contribute lightweight inference, validation, storage, or other verified services.
6. All figures are provisional governance proposals. Validate with simulations and tests before implementing or promising payments.

Note: model file size alone is not a reliable measure of quality. Quantization, architecture, task and available hardware all matter.
