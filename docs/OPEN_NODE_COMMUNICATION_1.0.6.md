# QBitcoin 1.0.6 — Compact, secure node communication

**Status:** Architecture proposal only; not implemented or benchmarked.

## Goal
Connect Ubuntu/Linux nodes in homes, offices, workshops and other suitable buildings using small, authenticated messages. Keep the system open and usable for paid AI work, useful heat and Home Assistant integration.

## Design
- Use a compact, versioned binary message format (evaluate CBOR or Protocol Buffers) over existing TCP/IP connections. No audio modem tones are needed on an IP network.
- Define message types: HELLO, CAPABILITIES, JOB_OFFER, JOB_ACCEPT, JOB_RESULT, HEARTBEAT, ERROR, and GOODBYE.
- Use length framing, message IDs, version negotiation, bounded payload sizes, replay protection and explicit error codes.
- Authenticate each node and encrypt traffic with well-reviewed TLS 1.3 or a private WireGuard/Tailscale tunnel as appropriate. Binary encoding alone is not encryption.
- Compress only when beneficial; tiny messages can become larger when compressed. Large model weights and datasets should use separate chunked transfers with hashes and resumability.
- Preserve Home Assistant integration via a documented local API/MQTT bridge, not by exposing raw node commands to the internet.
- For future Open Compute Riser hardware, I2C/SPI/CAN or serial may be suitable for local sensors and controllers; they are not substitutes for internet networking and require their own threat model.
- Publish protocol documentation, reference implementation and interoperability tests under an open licence before claiming compatibility.

## First measurements
Compare JSON and a candidate binary format for byte size, CPU overhead, latency, reconnect reliability and security; test 2–4 Ubuntu machines and one node moved between networks with explicit workplace permission. Record actual measurements rather than promising a percentage reduction.

## Project principles
Continue the people-first design of v1.0.5: welcome independent contributors in any suitable building; seek useful paid computing and heat reuse; treat the proposed 1% commercial data-centre reward rate as an unimplemented economic policy. No earnings are guaranteed.

## Next milestone
Implement a small authenticated HELLO/CAPABILITIES/HEARTBEAT exchange with test vectors, then compare encoded packet sizes and benchmark under realistic network conditions.
