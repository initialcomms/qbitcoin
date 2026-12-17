# QBitcoin 1.x — provider-independent coordinator deployment

Status: planning documentation only. No public coordinator deployed and no DNS changes made.

## Hosting choices
DigitalOcean is optional, not mandatory. An approved coordinator operator can use a self-hosted Ubuntu server, a Windows 11 Pro Hyper-V Ubuntu VM, a business server, DigitalOcean, or another VPS/cloud provider. The same software should work on any compatible host.

For public internet reachability, the coordinator needs a reachable **public IPv4 or global IPv6 address**, or an explicitly configured secure tunnel/reverse proxy. A static public IP is convenient, but a stable DNS name with properly maintained DNS can also work. A fixed private LAN address (such as 192.168.x.x) alone is **not** globally reachable. CGNAT and ISP inbound-port restrictions may require a different ingress method. Do not expose an unprotected service or use unrestricted port forwarding.

## DNS and endpoint
A chosen hostname such as `api.gunkai.co.uk` may point via A (IPv4) or AAAA (IPv6) to the operator's public endpoint, independently of hosting company. The coordinator endpoint must use HTTPS/TLS with a valid certificate matching the hostname, authentication, node identity validation, revocation and rate limiting. Do not configure worker agents to blindly trust arbitrary IP addresses or disable certificate checks. If using a raw IP address, use a properly validated IP-address certificate or an authenticated overlay, not an insecure certificate exception.

Domain ownership and DNS are independent of server hosting. Before changing `gunkai.co.uk` nameservers, inventory and preserve all existing records, especially MX, SPF, DKIM, DMARC, A, AAAA, CNAME and TXT. No DNS or registrar changes have been made.

Proposed hostnames: `qbitcoin.gunkai.co.uk` (site), `ai.gunkai.co.uk` (authenticated AI), `api.gunkai.co.uk` (future coordinator API), `nodes.gunkai.co.uk` (private administration).

## First local pilot — Windows 11 Pro
1. Create an Ubuntu 24.04 LTS VM using Hyper-V, with an External Virtual Switch when LAN access is needed.
2. Give the VM a stable LAN address via DHCP reservation or a correctly configured static address.
3. Install the worker and Cockpit, test locally, and verify real worker telemetry. Restrict Cockpit TCP 9090 to trusted LAN/VPN clients.
4. Keep worker connections outbound; do not open router ports for home workers.

## Optional public coordinator — any provider
1. Provision a compatible Ubuntu host and verify its reachable public IPv4/IPv6 endpoint or secure ingress arrangement.
2. Configure SSH-key administration, non-root user, automatic updates, backups, monitoring, restrictive host/cloud firewalls for both IP families, and TLS.
3. Point the approved DNS hostname to the endpoint only when the service is ready and authorised. Test DNS, TLS, firewall rules, authenticated enrollment and node revocation.
4. Never expose an unauthenticated API, Ollama instance, private admin panel or worker port.
5. Keep coordination distinct from blockchain consensus or token issuance.

## Release gates
Coordinator registration, authenticated job transport, node revocation, worker isolation, abuse controls, audit logs and fail-safe behavior require implementation and testing before public use. Cryptocurrency rewards, quantum-resistant security and distributed consensus are not live or audited.

Project: https://github.com/initialcomms/qbitcoin
Architecture: https://github.com/initialcomms/qbitcoin/blob/main/docs/architecture/multi-node-control-plane.md

## Single-port ingress and installer-managed host firewall (proposal, 17 December 2026)
- The preferred public coordinator deployment exposes **TCP 443 only** from the router to the coordinator's reserved/fixed LAN IP. A reverse proxy/API gateway terminates TLS and routes authenticated traffic to internal services over localhost, Unix sockets, or an isolated internal network.
- No blanket forwarding of all ports. TCP 443 should only be forwarded **after** a hardened gateway, valid TLS certificate, authentication, rate limiting, node revocation and security tests are in place. Until then, keep the pilot LAN-only or VPN-only.
- Workers connect outbound to the coordinator over authenticated HTTPS/TLS; home worker nodes do not need inbound router port forwarding.
- Installer may propose and, after explicit administrator consent, configure the **Ubuntu host firewall** (e.g. UFW/nftables): deny unsolicited inbound by default; permit TCP 443 only on a public coordinator; allow SSH TCP 22 and Cockpit TCP 9090 only from specified trusted LAN/VPN/admin ranges where required; enforce both IPv4 and IPv6 policies. Avoid locking out the administrator: confirm management access before enforcing.
- The application must **not** silently modify router/NAT rules, enable UPnP/NAT-PMP/PCP, or open additional public ports. Router changes remain explicit, manual operator actions.
- Cockpit should show a read-only list of active listening ports, the firewall policy, the proposed change and the reason for each exception. Adding a feature that needs a new port requires an authenticated, auditable approval step and rollback path. Never assume a host firewall exception automatically changes upstream routers/cloud firewalls.
- Other public ports are not automatically necessary for separate services: route supported HTTPS applications behind the gateway; if a protocol genuinely requires a separate port, document the security justification and require approval.
- This is design guidance, not a claim that the installer, reverse proxy, or automatic firewall controls are implemented.
