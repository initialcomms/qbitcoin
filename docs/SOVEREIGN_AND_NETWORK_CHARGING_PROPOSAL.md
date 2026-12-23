# QBitcoin contribution and sovereign usage model — proposal (1.x)

**Status:** Design proposal only. No live QBit coin, billing, payment processor, or production network. This document does not implement billing.

## User choice

A node operator chooses their own mode and can change it with clear consent:

| Mode | Share compute/storage? | Local AI usage | Network usage | Rewards |
|---|---|---|---|---|
| Sovereign / local-only | No | Free of QBitcoin charges | Disabled unless explicitly opted in | No network contribution rewards |
| Sovereign / network consumer | No | Free of QBitcoin charges | Metered usage, funded wallet or other approved payment method | No compute contribution rewards |
| Contributor | Opt-in resources and schedules only | Free of QBitcoin charges | Metered usage, potentially offset by earned credits | Verified contributions only |

**No forced sharing.** Private mode must not expose inference endpoints, models, files, prompts, logs, GPU time, or local storage to other participants. Participation is opt-in, with visible limits and an immediate pause/stop control. A user can disconnect and continue using supported local models independently.

## Charging principles

1. **Never charge QBitcoin network fees for work performed entirely on the user's own hardware.** Local electricity, hardware and third-party software costs remain the user's responsibility.
2. **Charge only for explicitly requested remote resources**, such as external inference, storage or hosted services. Show an estimated price and spending cap before the job starts; report actual verified consumption afterwards.
3. Pricing should be transparent and workload-based (e.g. verified GPU-seconds, model class, tokens, storage GiB-month, retrieval/egress), not a blanket charge for owning a powerful computer.
4. Keep a sovereign user's wallet optional for local-only mode. A funded wallet is one possible way to pay for remote work, not a condition of running local AI.
5. Make network charges independent of contribution rewards. Operators who contribute may receive simulated credits for verified work; do not promise QBit value or income.
6. Preserve privacy: remote compute requires informed disclosure that task data will leave the device; prefer encryption, data minimisation and clearly stated trust limitations. Do not imply remote providers cannot access plaintext required for inference.

## Capacity-aware reward proposal

See [AI memory reward tiers](AI_MEMORY_REWARD_TIERS_PROPOSAL.md). The 80 GiB+ premium tier and 160 GiB+ high-capacity tier apply **only to opted-in, verified remote AI work**. Owning large RAM/VRAM or choosing sovereign mode never triggers reward eligibility or a penalty.

## Future Cockpit controls

- **Sovereign (no sharing)** as a clear onboarding choice.
- Separate toggles for **Allow remote jobs**, **Allow storage contributions**, and **Use network resources** (all off by default).
- Visible **maximum spend**, **maximum contributed resources**, and **pause sharing** controls.
- Display **local vs remote job**, estimated and actual charges, verified test credits, and current privacy status.
- Require explicit confirmation before enabling remote compute or spending funds.

This is a proposal for review and simulation before implementation.
