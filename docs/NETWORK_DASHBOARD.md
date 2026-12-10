# Public QBitcoin network dashboard

The static dashboard source is [docs/index.html](index.html). It intentionally displays **Awaiting verified live telemetry** until a real telemetry publisher exists. GitHub stars, installs, wallet addresses and active people are different things.

## Publish via GitHub Pages
Repository Settings → Pages → Deploy from a branch → main → /docs. This must be enabled by a repository administrator. Once enabled, the expected URL is https://initialcomms.github.io/qbitcoin/ (not verified live).

## Future data feed
A trusted, authenticated aggregation service can periodically generate `docs/stats.json` with this shape:

```json
{"status":"live","verified":true,"updated_at":"2026-12-10T22:00:00Z","active_nodes":0,"registered_addresses":0,"active_users":null,"available_compute_nodes":0,"completed_jobs":0,"network_bytes_24h":0}
```

Do not publish a live flag or zeros until a real measurement exists. Page rejects missing, unverified or more-than-five-minute-old data. Use an independently secured collection service with node authentication, heartbeat expiry, deduplication and aggregation. Do not commit tokens, IP addresses, individual identities or raw heartbeats. Unique active people cannot be reliably inferred from devices or addresses without privacy-aware opt-in identity methodology. Public status is operational telemetry, not a guarantee of accuracy. Publishing every five minutes through GitHub commits may be noisy; a separately hosted public JSON endpoint may be better for production, requiring a dashboard code change and appropriate CORS/security review.

## 30 billion target
The user's latest target is **30 billion potential addresses**, not 30 billion distinct people. The current 20-billion architecture document is a prior target; a revised capacity specification and benchmarks are needed before any engineering claim.
