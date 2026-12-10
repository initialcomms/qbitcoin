# QBitcoin 1.0.9 — Mobile-first interface specification

Status: **design proposal only**. This release documents an interface; it does not claim a functioning wallet, paid computing service, or deployed mobile application.

## Goal
Build a polished, iPhone-inspired but original, accessible interface that works in mobile browsers and scales to desktop. Serve individuals and organisations operating compute equipment in homes, offices, workshops and other suitable buildings. Do not restrict the product to households.

## Design language
- Responsive, mobile-first layout with rounded cards, generous spacing, clear typography, subtle motion, and light/dark modes.
- Bottom navigation on phones: Dashboard, Compute, Wallet, Network, Settings. Sidebar navigation on desktop.
- Accessible contrast, keyboard navigation, screen-reader labels, reduced-motion support and large touch targets.
- Use original QBitcoin branding; do not copy Apple assets or imply Apple affiliation.

## Screens
1. **Dashboard:** connection state, available hardware, current workload, measured power (W), heat output estimate (W), job progress, verified rewards, and clearly marked projected values.
2. **Compute:** join/pause worker, CPU/GPU selection, temperature and power ceilings, job permissions, and live error reporting.
3. **Heat and energy:** optional Home Assistant integration, solar availability, electricity tariffs, heating demand and scheduling. Never bypass hardware thermal protections.
4. **Wallet:** balance and transaction history; show demo credits distinctly from any future transferable token. No exchange-rate or earnings promises.
5. **Network:** nearby/assigned peers, connection quality, jobs completed, verification status and privacy controls.
6. **Settings:** onboarding, device pairing, notifications, privacy, security, recovery and accessibility.

## User experience
- Three-step onboarding: understand the experimental status; inspect hardware and energy costs; explicitly opt in to compute.
- Default to read-only preview. Require confirmation before enabling workloads or connecting integrations.
- Show offline, syncing, degraded and failed states; never fabricate live metrics.
- Provide responsive skeleton states, gentle transitions and clear error recovery.
- Distinguish **demo**, **estimated**, **measured**, and **verified** data at every relevant display.

## Implementation plan
- Build a responsive progressive web app first, with reusable design tokens and components.
- Add a typed API contract for worker status, tasks, power telemetry and demo credits.
- Implement mocked data screens before connecting real Ubuntu worker APIs.
- Add authenticated sessions, secure device pairing, least-privilege integration tokens and safe pause controls.
- Test on small Android and iPhone screens, tablets, desktop, assistive technologies and slow connections.
- Never display a simulated reward as spendable money.

## Acceptance criteria for a future implementation
- All five navigation destinations usable at 320px width and desktop.
- No horizontal overflow, accessible keyboard focus and reduced-motion mode.
- Explicit online/offline status and demo labels.
- No device control without authenticated, confirmed actions.
- Automated UI tests plus real-device usability testing.

This version is a **UI/UX specification**, not a shipped application. It builds on the proposed 1.0.8 network architecture.
