# QBitcoin — Personal AI Domains (design proposal, 1.x)

## Goal
Let an owner of an AI specialist instance bind an owned domain or subdomain to their AI, choose private, invited, or public access, and optionally offer its expertise to the wider QBitcoin network. This is a design proposal, not deployed functionality.

## Architecture
- A master/coordinator manages a registry of AI instances, their owner, specialist type, endpoint, visibility, and permissions. Coordinator administration and personal AI ownership are separate roles.
- Owner proves control of a domain with a time-limited DNS TXT challenge. Never allow arbitrary users to claim someone else's hostname.
- For IPv6 direct hosting, publish an AAAA record pointing to a stable IPv6 endpoint; for changing addresses use an authenticated DNS updater. A domain name is not an authentication mechanism.
- Prefer a hardened HTTPS reverse proxy/gateway with ACME certificates, host routing, rate limits, and WAF/abuse controls; private worker machines remain outbound-only and are reached via an authenticated tunnel. Do not require direct inbound IPv6 to a home worker.
- Modes: **Private** (owner login and MFA, no public route), **Invited** (explicit identities, per-user permissions), **Public** (opt-in, rate-limited API/chat; no access to private folders by default).
- Separate public inference endpoints from administrative endpoints; enforce authorization at the application and data layers, not only IP firewall rules. Do not rely on obscure IPv6 addresses for security.
- Private workspaces, uploaded documents, prompts, logs and model state remain isolated per tenant. A public specialist may publish only explicitly approved knowledge, never implicitly expose the owner's files or conversations.
- All coordinator-worker traffic is authenticated and encrypted; adopt reviewed cryptographic libraries and a documented post-quantum migration plan. IPv6 does not itself make the system quantum-resistant.
- Multi-node coordinators use a shared desired-state registry, health checks and failover. DNS TTL and caches mean DNS alone does not provide instant failover. Consider load balancing and service discovery.
- Protect against SSRF in domain validation, DNS rebinding, hostile host headers, wildcard tenant confusion, unsafe plugins, prompt injection, abuse and denial of service. Include quotas, audit trails, key rotation, revocation, backups and incident response.

## Proposed Cockpit flow
1. Create an AI specialist (e.g. Engineering, Mental Health, Investment).
2. Select **Domains → Add domain**, enter `ai.example.com`.
3. Verify ownership by DNS TXT; display suggested AAAA/CNAME records based on deployment mode.
4. Choose **Private / Invited / Public**; preview exactly what will be exposed.
5. Provision TLS, configure gateway and permissions, run a health and security check.
6. Enable the hostname only after verification; allow instant disable/revoke.

## Delivery and acceptance tests
- Phase 1: one DigitalOcean gateway/coordinator and one test specialist behind HTTPS, with domain verification.
- Phase 2: private and invited access with MFA, ACLs and negative authorization tests.
- Phase 3: public opt-in sharing with rate limits, moderation/abuse controls and tenant isolation tests.
- Phase 4: IPv6 multi-node failover, tunnelled workers, certificate renewal, monitoring and penetration review.

**Status:** specification only; not yet coded, deployed, or security audited.
