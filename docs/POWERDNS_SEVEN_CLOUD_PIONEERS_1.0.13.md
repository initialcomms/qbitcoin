# QBitcoin v1.0.13 — Seven-cloud PowerDNS pioneer guide

**Status: design and manual test instructions only.** No cloud accounts, DNS domains, servers or credentials have been provisioned. These are seven practical international providers, **not a verified ranking by market share**. Costs, region availability and policies change; check each provider before provisioning.

## Seven candidate providers and official getting-started links

| Provider | Create a Linux VM | Network / firewall guidance |
|---|---|---|
| Amazon Web Services (AWS EC2) | [EC2 launch guide](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EC2_GetStarted.html) | [Security groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html) |
| Microsoft Azure | [Linux VM quickstart](https://learn.microsoft.com/en-us/azure/virtual-machines/linux/quick-create-portal) | [Network security groups](https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview) |
| Google Cloud | [Compute Engine VM](https://cloud.google.com/compute/docs/instances/create-start-instance) | [VPC firewall](https://cloud.google.com/firewall/docs/firewalls) |
| DigitalOcean | [Create Droplets](https://docs.digitalocean.com/products/droplets/how-to/create/) | [Cloud Firewalls](https://docs.digitalocean.com/products/networking/firewalls/how-to/create/) |
| Oracle Cloud Infrastructure | [Create compute instance](https://docs.oracle.com/en-us/iaas/Content/Compute/Tasks/launchinginstance.htm) | [Network security groups](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/networksecuritygroups.htm) |
| Akamai Connected Cloud (Linode) | [Create Linode](https://techdocs.akamai.com/cloud-computing/docs/create-a-linode) | [Cloud Firewalls](https://techdocs.akamai.com/cloud-computing/docs/getting-started-with-cloud-firewalls) |
| OVHcloud | [Create public cloud instance](https://help.ovhcloud.com/csm/en-public-cloud-compute-getting-started?id=kb_article_view&sysparm_article=KB0051011) | [Public Cloud documentation](https://help.ovhcloud.com/csm/en-public-cloud?id=kb_browse_cat&kb_category=2f1f0a7f1b4e5010f0781e2f6e4bcb46) |

Rackspace can be considered as an eighth alternative if its managed offering and costs suit the project.

## Manual staging procedure (repeat on each provider)

1. Create an account with MFA, billing alerts and a least-privilege administrator. Confirm the VM and bandwidth costs; use an Ubuntu LTS VM in a **different region and provider failure domain**. Start with only two or three pilot servers, not all seven.
2. Configure the cloud firewall: SSH only from a trusted management IP or VPN; **do not expose the PowerDNS HTTP API**. DNS UDP/TCP 53 should only be public when you intentionally operate authoritative public DNS with a registered delegated test domain.
3. Install and update Ubuntu security packages. Follow [PowerDNS Authoritative documentation](https://doc.powerdns.com/authoritative/) and the [distribution-specific installation guidance](https://doc.powerdns.com/authoritative/installation.html). Choose a supported backend (such as SQLite for a small isolated pilot or a properly administered replicated backend); do not assume copying SQLite files is safe replication.
4. Configure a **test-only DNS zone** under a domain you control. Use [PowerDNS API documentation](https://doc.powerdns.com/authoritative/http-api/) to enable the API only on loopback or a private VPN interface, with a long random API key held in a secret manager, never in Git or an AI prompt.
5. Arrange authoritative zone replication or a controlled zone distribution workflow and test it; a collection of independent PowerDNS installations is **not** automatically redundant or consistent. Configure registrar NS delegation only after testing all authoritative nameservers, glue where required, and DNSSEC if appropriate.
6. Run an external health checker from at least two independent regions. For any failover change, require a minimum observation window, an approved target, rate limits, a full audit log, and an automatic rollback plan. DNS caching and TTL mean changes are **not instant**.
7. Only then test a simulated Gunkai infrastructure worker proposing a change. A separately authenticated controller checks policy and operator approval before writing DNS. Never give an AI worker unrestricted PowerDNS API access.
8. Test provider failure, stale secondary DNS, certificate expiry, API unavailability, zone rollback, backup restoration, and cost alerts before treating the service as reliable.

## Architecture

- **Bootstrap:** ordinary DNS for stable discovery endpoints; community peers can be introduced later, but do not rely on unverified self-advertised endpoints.
- **Pioneers:** geographically and operationally separated discovery/coordinator nodes on different providers. PowerDNS is authoritative DNS, **not** the coordinator, peer protocol or a full load-balancer.
- **AI workers:** may monitor health and propose changes. A deterministic policy controller owns the limited DNS write capability.
- **Rewards:** simulated, capped bonuses for independently verified useful regional coverage, uptime and resilience; avoid paying simply for claimed IP location, distance, domain ownership or number of nodes.
- **Privacy:** publish at most opt-in coarse regions on any map; do not publish home addresses or precise node IPs.

## What remains to implement

No automatic multi-cloud provisioning, working DNS failover, AI controller, real reward ledger, signed production installer or public pioneer network exists yet. A future release should add provider-neutral Infrastructure-as-Code, isolated integration tests, secret handling, audit logs and staged rollouts. Do not deploy a production DNS zone using this guide alone.
