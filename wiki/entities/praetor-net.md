---
title: praetor-net
kind: entity
topics: [game-network]
sources:
  - wiki/sources/descriptions/LeonidaMP__praetor-net.md
updated: 2026-12-13
confidence: high
---

# praetor-net

**PRAETOR NET** (LeonidaMP) — a high-performance raw UDP game networking stack in Rust designed to synchronize thousands of game clients over raw UDP. It features robust end-to-end security, including an X-Wing hybrid post-quantum handshake, ChaCha20-Poly1305 record encryption, stateless cookie flood protection, replay rejection, tamper validation, and connection migration. The transport stack utilizes a multi-threaded snapshot pipeline, interest-radius filtering, delta snapshots with run-length encoding (RLE) compression, and an ordered reliable control channel. It is primarily intended for game developers and security researchers building highly scalable, latency-sensitive, and secure multiplayer game architectures. (source: wiki/sources/descriptions/LeonidaMP__praetor-net.md)

## Links

- Repo: https://github.com/LeonidaMP/praetor-net

## Related

[[overviews/game-network]]
