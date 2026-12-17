# Gunkai two-node access control — prototype only

The included Python module demonstrates a **default-deny allowlist** for authenticated node public keys. It has **not been connected to the Gunkai coordinator or networking transport**. It does not currently block anyone from a running service.

## Try the policy locally

From the repository root, using Python 3.10+:

```bash
python3 -m unittest discover -s security -p 'test_*.py'
```

Create a local JSON file (do not commit private keys):

```json
{"allowed_public_keys":[]}
```

An empty list denies all nodes. Once a secure, authenticated transport exists, the operator can add the **public** key of the home node and the authorised work node. Never add arbitrary keys or use user-supplied strings without cryptographic handshake verification. This prototype deliberately does not generate keys, install certificates, open firewall ports, or modify network access.

## Before real enforcement

1. Implement mutual authentication and authenticated encrypted transport (for example WireGuard or mTLS), with proper key rotation and revocation.
2. Call the access policy **after** verifying the peer's key, before accepting registration, tasks or rewards.
3. Apply default-deny firewall rules and keep coordinator endpoints private.
4. Build a separately reviewed compliance policy for applicable sanctions and prohibited jurisdictions, with legitimate appeals and data minimisation. Nationality alone is not a disqualifier.
5. Do not rely on IP geolocation as proof of residence or sanctions status. Do not claim the software can guarantee exclusion from a fully permissionless network.

**No live public registration, sanctions screening or coin issuance is implemented by this module.**
