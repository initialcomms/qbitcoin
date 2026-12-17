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
