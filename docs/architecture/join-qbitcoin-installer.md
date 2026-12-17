# Join QBitcoin — founding member installation plan

Status: agreed next implementation priority, **not yet built or tested**. Target incremental 1.x releases.

## One software stack, three installation choices
1. **Native Ubuntu/Linux:** install worker services directly on a supported Ubuntu host.
2. **Windows 11 Pro + Hyper-V:** guide the user through enabling Hyper-V, creating an Ubuntu 24.04 LTS Generation 2 VM, and installing the same Linux worker. Windows remains intact.
3. **Hosted Ubuntu:** use DigitalOcean or any compatible hosting provider, or a self-hosted public server. No vendor-specific requirement.

The installer must ask whether the machine is an ordinary **worker** or an approved **coordinator**. Merely having a fixed IP must not grant coordinator authority or founding membership.

## Installer experience
- Clear Join QBitcoin workflow with hardware checks, required permissions, resource limits, supported Ubuntu version and estimated electricity/hosting implications.
- Detect networking (IPv4, IPv6, DNS, NAT/CGNAT, firewall) and explain it. Prefer authenticated outbound worker connections; workers need **no inbound port forwarding**.
- For a coordinator, use a reachable public IPv6 or IPv4 endpoint or secured ingress/overlay, with validated TLS and explicit operator enrollment. A static IP is optional if a stable DNS endpoint is maintained.
- Configure **host** firewall only with explicit administrator consent, default-deny inbound; prefer public TCP 443 for a secured coordinator, restrict SSH and Cockpit to trusted management networks. Show planned rules, test access, support rollback. Never automatically change router NAT/firewall rules or enable UPnP.
- Install or configure Cockpit and QBitcoin services; show actual local status, telemetry freshness, resource usage and test-job outcome. Never present simulated credits as live monetary rewards.
- Provide signed/verifiable packages, pinned dependencies, checksums, uninstall and update paths. Avoid unaudited curl-to-shell installers and never collect credentials.
- Offer private/invite-only/public AI choices only when isolation, authentication and abuse controls are actually implemented.

## Founding members
- Installation path, hosting provider, equipment spending and compute power must **not** purchase extra governance votes.
- Founding member admission and any one-member-one-vote policy are governed separately by the proposed founding council rules, with identity, consent, review and appeal.
- Proposed hourly rewards, badges, protection fund and infrastructure contributions are **not live**, guaranteed, or an investment offering.

## Milestones / acceptance
1. Build a safe, repeatable Ubuntu worker installer with a dry-run mode and local-only testing.
2. Test on native Ubuntu and Ubuntu 24.04 in Windows 11 Pro Hyper-V, including IPv6 and firewall lockout recovery.
3. Test worker enrollment to a lab coordinator over outbound authenticated TLS, with revocation and no inbound worker ports.
4. Package provider-independent coordinator installation; test public IPv6 and IPv4 endpoints behind TCP 443 on self-hosted and hosted environments.
5. Add guided Cockpit setup, diagnostics, clear errors and clean uninstall; publish verified instructions for founding members.

Related documents:
- [Provider-independent deployment](../deployment/gunkai-digitalocean-launch.md)
- [Multi-node control plane](multi-node-control-plane.md)
- [Founding members governance](../governance/founding-members-council.md)

## Optional Home Assistant on coordinator/master installations
- During coordinator setup, offer **Install Home Assistant?** (default No). Explain that Home Assistant is optional and is not required to run QBitcoin or become a founding member.
- Recommend a separate Home Assistant OS VM for full add-on/supervisor functionality, especially on Windows 11 Pro Hyper-V; on an Ubuntu host, offer an explicitly supported isolated deployment (for example Home Assistant Container) with clear feature limitations. Do not install Home Assistant Supervised directly onto the QBitcoin Ubuntu host.
- Check CPU, RAM, disk and network capacity before offering co-location. Avoid overcommitting compute that QBitcoin workers need.
- Provide a Cockpit **Home Assistant** tile showing configured URL, reachable/unreachable status, and a link to its authenticated web UI. Never claim QBitcoin automatically tracks smart-home devices without a configured integration.
- Optionally integrate Home Assistant sensor data into QBitcoin Cockpit for node power, temperatures, energy costs and automation schedules using explicitly approved, least-privilege credentials; avoid storing tokens in the browser or Git repository.
- Keep Home Assistant on a private LAN/VPN, with no default public port forwarding. The QBitcoin public TCP 443 coordinator endpoint must not automatically expose Home Assistant's TCP 8123.
- Require consent for firewall changes, show rollback and uninstall options, and keep Home Assistant upgrades, backups and credentials independent of QBitcoin.
- Installer must work identically when Home Assistant is declined or already installed; offer **Connect existing Home Assistant** instead of duplicating installations.
- Acceptance tests: install/skip/existing-instance flows; verify dashboard link and health check; verify isolation, no accidental internet exposure, and no resource starvation. **Planned feature, not yet implemented or tested.**
