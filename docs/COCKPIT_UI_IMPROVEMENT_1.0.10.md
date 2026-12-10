# QBitcoin 1.0.10 — Cockpit UI improvement

**Status:** incremental design update to v1.0.9, not a major version and not a functioning app.

## Concept
Name the primary QBitcoin interface **QBitcoin Cockpit**. Keep the polished, mobile-first, iPhone-inspired original design from 1.0.9, while organising its most important controls into one intuitive control centre for homes, offices, workshops and other suitable buildings.

## Cockpit overview
- **Compute:** worker online/offline state, current job, CPU/GPU use and measured device temperatures.
- **Energy:** measured watts, electricity tariff, solar input where available and estimated running cost.
- **Useful heat:** estimated heat output and optional Home Assistant heating demand.
- **Rewards:** verified demo credits clearly distinguished from estimates; no claims of monetary value.
- **Network:** connected peers, job progress, and connectivity/health status.

## One-touch operating modes
- **Balanced:** obey user-defined energy, heat and compute preferences.
- **Heat priority:** schedule eligible workloads only when heating is useful and economics/safety permit.
- **Low-cost energy:** prefer low tariff or surplus solar windows.
- **Compute priority:** allow higher performance only within user-approved power and temperature limits.
- **Pause:** stop accepting new jobs and safely drain or cancel current work.

All modes are **proposed controls**, not yet implemented. Switching modes must require authentication and show what will change. Never override firmware, electrical, thermal or system safety limits.

## UX refinement
Use rounded, readable cards; simple status labels; restrained animations; accessible light/dark themes; large touch targets; and a compact phone layout that expands to tablets and desktops. Surface faults and offline status prominently. Avoid presenting mocked values as live telemetry.

## Delivery milestones
1. Static Cockpit design with clearly labelled example metrics.
2. Responsive interactive prototype with simulated controls.
3. Authenticated integration with actual Ubuntu worker status.
4. Optional Home Assistant integration and measured energy/heat telemetry.
5. Device testing, accessibility review and safety validation.

## Relationship to previous versions
This is a small enhancement to the v1.0.9 UI proposal. It does not replace the v1.0.8 network architecture or claim a production-ready application.
