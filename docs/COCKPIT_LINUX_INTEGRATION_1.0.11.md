# QBitcoin 1.0.11 — Integration with Cockpit for Linux

**Status: proposed integration, not implemented.**

## Clarification
**Cockpit** refers to the existing open-source Linux web administration software (typically served on port 9090), not a newly invented QBitcoin dashboard. The QBitcoin UI should be packaged as a **Cockpit extension** inside the established Linux administration interface. The mobile-first design in 1.0.9 and 1.0.10 remains a visual direction, not a replacement for Cockpit.

## Proposed Cockpit extension
- Add a **QBitcoin** navigation entry to Cockpit using its supported package/manifest extension mechanism.
- Present worker status, CPU/GPU utilisation, active jobs, job verification, energy telemetry, heat estimates, and clearly labelled *demo* credits.
- Provide pause/resume and policy controls through a narrowly scoped local QBitcoin service, with explicit permissions and confirmations.
- Integrate optional Home Assistant control separately, only after user opt-in.
- Reuse Cockpit's login/session and host administration capabilities; do not build an independent privileged web login.
- Use a responsive UI suitable for mobile, tablet and desktop within Cockpit.

## Architecture
1. Existing Cockpit web interface loads the QBitcoin extension.
2. The extension reads status from an authenticated, least-privilege local QBitcoin service/API.
3. QBitcoin worker process runs independently of the browser and reports jobs, power and health.
4. Optional integrations (GPU telemetry, Home Assistant, tariffs) have scoped credentials and graceful fallback when unavailable.
5. Control actions are audited, validated and restricted to permitted users. Never expose raw command execution through the UI.

## Practical milestones
1. Inspect the current Linux worker/prototype and Cockpit extension APIs.
2. Build a minimal installable Cockpit package with a QBitcoin menu item and read-only demo status.
3. Connect actual local worker state; test disconnected/error states.
4. Add authenticated pause/resume controls and safety limits.
5. Add optional telemetry and Home Assistant integration.
6. Package/test on supported Ubuntu and other Linux distributions, with documented installation and removal.

## Security and honesty
Do not expose Cockpit directly to the public internet without appropriate network security. No fabricated live metrics or spendable token claims. Computing rewards and heat estimates must be labelled according to whether they are simulated, estimated or measured.

**This document records the correct target integration. No Cockpit extension, installer, or production-ready QBitcoin integration is delivered by this documentation update.**
