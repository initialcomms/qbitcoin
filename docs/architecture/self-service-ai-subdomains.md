# QBitcoin: self-service AI subdomains (proposed)

## Goal
Allow a registered QBitcoin user to request a personal AI hostname under an operator-controlled domain such as `peter.gunkai.co.uk`, without giving that user DigitalOcean DNS credentials.

## Architecture
- Operator retains registrar and DigitalOcean DNS control.
- Set a wildcard DNS AAAA record for `*.gunkai.co.uk` to a hardened IPv6 HTTPS gateway, or provision per-user records through a tightly scoped backend DNS API. Prefer a dedicated namespace such as `*.ai.gunkai.co.uk` to avoid collisions with reserved hostnames.
- Reverse proxy resolves requested hostname to an authenticated tenant configuration and routes to the tenant's authorised AI service; never route based solely on untrusted Host headers.
- Provide wildcard TLS certificate through DNS-01 challenge, with secure automated renewal; HTTPS required.
- Cockpit: choose an available name, select AI specialist, set Private / Invite Only / Public, and activate. Validate ownership, reserved names, Unicode confusables, quotas and abuse reports.
- Enforce tenant isolation, per-user authentication and authorization, rate limits, logging with privacy safeguards, prompt/file isolation, and deny access to private folders by default.
- Private mode requires identity authentication or VPN/identity-aware access; DNS and a public TLS endpoint alone do not make an AI private.
- Public AI access must not imply public access to the user's files, local computer or admin interface.
- Workers initiate outbound authenticated connections; no home inbound port forwarding.
- DNS changes, gateway deployment and public availability require separate operator approval and security testing.

## First milestone
Implement a hostname reservation registry and Cockpit settings screen, then a staging reverse proxy and automated TLS; test tenant isolation and abuse protections before enabling public users. This is a design, not a deployed service.
