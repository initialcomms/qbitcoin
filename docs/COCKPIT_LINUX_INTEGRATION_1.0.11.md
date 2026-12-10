# QBitcoin 1.0.11 — Integration with Cockpit for Linux

**Status:** initial read-only extension code published; **not yet tested on a real Linux host**. Worker/API integration and controls are not implemented.

## Clarification
Cockpit means the existing open-source Linux web administration interface, typically served on port 9090. QBitcoin is intended to appear **inside Cockpit as an extension**, not to replace Cockpit or create a separate product with the same name. Earlier mobile-first visual concepts in v1.0.9 and v1.0.10 remain design guidance only.

## Implemented so far
- [Extension source](../cockpit/qbitcoin/) includes a Cockpit manifest, responsive HTML and JavaScript.
- A QBitcoin navigation page and refreshable, unprivileged local `qbitcoin.service` status query are implemented in source.
- Compute, power, heat and rewards are explicitly marked Not connected.
- [Installation, checks, troubleshooting and removal instructions](../cockpit/README.md) are available.
- There has been **no real Linux host validation yet**; the extension does not install a worker or provide mining/cryptocurrency functionality.

## Proposed architecture
1. Cockpit loads the QBitcoin extension in the existing authenticated Linux management session.
2. The extension reads a narrowly scoped, local QBitcoin worker status API.
3. The independent worker reports actual jobs, hardware, energy and health data.
4. Optional GPU, tariff and Home Assistant integrations require opt-in and restricted credentials.
5. Pause/resume and policy controls require authorization, input validation, logging and safety checks.

## Next steps
1. Install the extension in a real Cockpit session and verify navigation, service detection and error handling.
2. Define and connect the local worker API; never fabricate measured metrics.
3. Add safe, authenticated controls.
4. Test accessibility, responsive layouts and supported Linux distributions.
5. Document packaging and deployment for general users.

## Security
Keep Cockpit behind trusted network access; do not publish it directly to the internet. Avoid unbounded shell execution and exposing secrets. Label simulated credits, estimated heat and measured energy separately. No guaranteed returns.

**The extension is an early working-code prototype, not a validated production integration.**
