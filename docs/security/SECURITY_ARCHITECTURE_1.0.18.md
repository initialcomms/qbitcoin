# QBitcoin security architecture — proposal 1.0.18

**Status:** Design specification, not an implemented or audited security guarantee. This is a public document; never commit secrets, private keys, tokens, residential IP addresses, or live infrastructure credentials.

## Threat model
Protect volunteer home workers, private documents, job integrity, coordinator availability, identity and credit accounting from internet scanning, malicious peers, compromised workers, malicious jobs, stolen credentials, denial of service, and future cryptographic advances. A compromised coordinator and malicious cloud provider are also in scope. No design can promise perfect or 'quantum-proof' security.

## Network boundaries
- **IPv6-first core**: coordinators and workers communicate over IPv6 where available. Any IPv4 bridge is an isolated, explicitly configured gateway. IPv6 is not encryption or quantum resistance.
- **Workers initiate outbound connections** to trusted endpoints. No inbound port forwarding, public Ollama listener, or publicly accessible worker API required.
- **No worker-to-worker IP disclosure by default**; use relayed job delivery and anonymized public node identifiers. Coordinators still see source IPs unless relays or privacy infrastructure are used.
- **Firewall default deny** inbound to workers. Coordinator exposes only explicitly necessary authenticated HTTPS ingress; SSH restricted to operator VPN or allowlisted administration. Apply cloud and host firewalls.
- **Stable coordinator DNS / floating addresses** for service continuity; do not treat fixed IPs as identities or authentication. Avoid publishing home IPs.
- **Separate management, job execution, database, and observability networks**. Database never exposed publicly.

## Identity, transport and post-quantum transition
- Enroll nodes with explicit approval and per-node identities; rotate and revoke credentials; use short-lived scoped tokens or certificates. Never trust an IP address alone.
- Use supported TLS 1.3 with strong classical authentication immediately. Evaluate standardized hybrid post-quantum key establishment (ML-KEM plus classical key agreement) only with well-maintained, interoperable libraries; do not invent crypto.
- Plan ML-DSA or SLH-DSA signatures for future identity, software updates and protocol messages where supported and independently reviewed. Record algorithm identifiers and support key migration and crypto agility.
- Protect against replay using nonces, expiry, idempotency keys and sequence validation. Mutual authentication and encrypted transport remain mandatory.
- A future quantum-resistant protocol must be tested, reviewed and accurately described; no claim of quantum-proof operation today.

## Jobs and volunteer safety
- Workers execute only allowlisted, versioned workload types. No remote shell, arbitrary uploaded executables or privileged containers.
- Enforce CPU, RAM, GPU, disk, network, power and time limits. Sandbox jobs with least privilege, restricted filesystem and egress. Isolate untrusted AI inputs.
- Signed job metadata, lease expiries, deduplication, audit trails and result verification. Credits are demonstration-only until fraud resistance and economic controls are independently validated.
- Limit malicious coordinator impact: workers independently enforce local resource caps and can stop/leave immediately.

## Private folders and AI specialists
- Documents remain local by default. Encrypt at rest; per-user and per-specialist ACLs. Explicit per-job permission before remote or third-party AI processing.
- Do not send private content to volunteer nodes or cloud AI by default. Separate indexing per workspace and show citations to original files.
- Treat retrieved documents and model outputs as untrusted; guard against prompt injection, cross-workspace leakage and data exfiltration.

## Cloud control plane
- DigitalOcean initial deployment: small hardened Ubuntu host, automatic security updates, non-root administration, SSH keys, firewall, backups, budget alerts, monitoring and incident logging.
- Multiple stateless coordinators behind load balancer; durable database with tested backups and failover. Separate scheduler coordination from cryptocurrency consensus.
- Use managed secrets, least-privilege service accounts, protected CI/CD, pinned dependencies, signed releases and vulnerability scanning.
- Never assume free cloud tiers or providers are permanent; require explicit spending limits and provider terms compliance.

## Security verification gates
1. Threat model reviewed; no secrets in Git history.
2. IPv6 worker outbound enrollment and credential revocation tested.
3. Unauthenticated requests rejected; replay and duplicate jobs rejected.
4. Firewall checks verify no public worker ports and no public database.
5. Worker sandbox and resource limits tested against hostile jobs.
6. Coordinator failure, compromised node and network partition simulations.
7. Private document access-control and cloud-consent tests.
8. Independent penetration test and cryptographic review before claims of production or post-quantum protection.

## First implementation milestone
Build a **minimal coordinator and worker enrollment prototype on a private network**, with authenticated outbound IPv6, allowlisted deterministic demo jobs, logs and revocation. Only then stage on DigitalOcean with carefully restricted ingress. This file is a security plan, not a running service.
