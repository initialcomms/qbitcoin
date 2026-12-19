# Gunkai v1.0.14 — compact AI-worker communication prototype

This release introduces **working local encoding and decoding of structured agent messages**, not a deployed agent network.

## Try it on Ubuntu

From the existing `~/qbitcoin` checkout, update after reviewing your local changes (`git status` then `git pull`) and run:

```bash
python3 -m gunkai.compact_protocol
python3 -m unittest -v test_gunkai_compact_protocol.py
```

Alternatively download the [repository ZIP](https://github.com/initialcomms/qbitcoin/archive/refs/heads/main.zip). No third-party Python packages are required.

## What is implemented

- Versioned `GK14` frame header, explicit payload length, optional zlib compression, maximum 1 MiB uncompressed JSON body.
- Structured fields: `id`, `sender`, `recipient`, `type` (`task`, `result`, `review`, `ack`) and `payload`.
- Demonstration of a planner passing a simple arithmetic task to a verifier and receiving a result **in one Python process**.
- Unit tests for basic round trips and malformed frames.

## What is not implemented

- No actual language-model workers, shared memory, sockets, encryption, authentication, distributed message broker, A2A or MCP interoperability, production benchmark, Cockpit monitor, or autonomous task execution.
- The demo is **not** a 500 kHz carrier or a 500 kbps connection. The useful performance measures will be bytes transferred, latency, verified tasks per second and CPU cost.
- JSON plus zlib is a conservative inspectable baseline, not necessarily the optimal binary format. Future benchmarks can compare CBOR, MessagePack, Protocol Buffers or FlatBuffers.

## Next safe steps

1. Add an authenticated local Unix-domain socket transport with explicit worker identities and resource limits.
2. Add a real planner/reviewer task queue and a readable, privacy-controlled Cockpit conversation log.
3. Benchmark 1, 10, 100 workers on available hardware, including backpressure and message sizes.
4. Add mutually authenticated encrypted inter-host communication, replay protection and authorization.
5. Build optional A2A and MCP adapters after verifying their actual protocol specifications.
6. Keep PowerDNS changes behind a separate audited policy controller; agent messages must never directly grant infrastructure privileges.

Do not expose this codec as a public network service. It is a developer prototype, with no cryptocurrency earnings.
