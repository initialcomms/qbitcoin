# QBitcoin 1.0 — Gunkai DigitalOcean launch plan

Status: deployment plan only. No DNS records changed, no Droplet provisioned, and no public QBitcoin service deployed by this commit.

## Domain
The owner has confirmed `gunkai.co.uk` (reported expiration 11 February 2031). Do not alter existing apex, MX, SPF, DKIM, DMARC or other DNS records without reviewing them and obtaining explicit approval.

Proposed hostnames:
- `qbitcoin.gunkai.co.uk`: public-facing site (initially invitation-only)
- `ai.gunkai.co.uk`: authenticated specialist AI gateway
- `api.gunkai.co.uk`: coordinator API (not public until implemented and tested)
- `nodes.gunkai.co.uk`: private administrative monitoring (VPN-only)

## Tomorrow: first DigitalOcean Droplet
1. Create one Ubuntu 24.04 LTS Droplet in London or a nearby region, Basic shared CPU, around 2 GiB RAM, using SSH-key authentication.
2. Enable DigitalOcean cloud firewall: SSH only from an approved admin IP/VPN; HTTPS 443 only when the application is hardened and ready; deny all other unsolicited inbound traffic. Restrict IPv4 and IPv6 equally.
3. Enable automatic security updates, non-root sudo administration, host firewall, backups, and monitoring. Never commit credentials to GitHub.
4. Confirm assigned IPv6 address and test inbound IPv6 reachability. Do not publish AAAA records until an HTTPS reverse proxy and intended service are operational.
5. Add only reviewed AAAA records for the approved hostnames; issue TLS certificates and verify renewals. IPv4 fallback, if needed, should be through an isolated gateway.
6. Keep worker connections outbound and authenticated; do not expose home-worker ports. Private AI files stay local unless explicitly shared.

## Release gates
- Coordinator registration, signed/authenticated jobs, worker isolation and access controls implemented and tested.
- Specialist AI endpoints require login, per-user permissions, rate limiting and abuse controls.
- Public claims must reflect real functionality; do not claim a functioning cryptocurrency, independently audited security, or quantum resistance until verified.
- Multi-coordinator failover, post-quantum migration and decentralised consensus remain future engineering milestones.

## Information needed after Droplet creation
Ubuntu version, RAM size, assigned public IPv6, and whether SSH access works. Never share passwords, private SSH keys or API tokens.
