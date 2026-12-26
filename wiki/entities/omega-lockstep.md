---
title: Omega-Lockstep
kind: entity
topics: [anti-cheat, game-network]
sources:
  - wiki/sources/descriptions/drakestapleton__omega-lockstep.md
updated: 2026-12-26
confidence: high
---

# Omega-Lockstep

**Omega-Lockstep** (drakestapleton/omega-lockstep) is a zero-rootkit, user-space game anti-cheat and deterministic multiplayer lockstep execution system designed to eliminate invasive kernel-level drivers and prevent client desynchronization. (source: wiki/sources/descriptions/drakestapleton__omega-lockstep.md)

## Capabilities

- **Cross-Architecture Determinism:** Achieves bit-exact deterministic multiplayer state replication across differing CPU architectures such as Apple Silicon, ARM64, and x86_64.
- **Advanced Mathematics & Physics:** Utilizes Strassen-49 for exact transform matrices and carry-conserving fixed-point physics integration to guarantee zero drift.
- **Cryptographic Commitments:** Implements post-quantum ML-KEM-3329 and ML-DSA-8380417 reduction algorithms for secure state commitments, preventing client-side memory tampering.
- **High-Performance Verification:** Provides game developers with a highly secure, non-invasive, and ultra-high-performance multiplayer state validation engine that detects speedhacks, teleports, and memory edits in sub-millisecond server verification times. (source: wiki/sources/descriptions/drakestapleton__omega-lockstep.md)

## Architecture

- **Zero-Rootkit User-Space Design:** Avoids invasive kernel drivers entirely by relying on cryptographic commitments and server-side state verification in user space.
- **Multiplayer State Replication:** Utilizes carry-conserving fixed-point physics and exact transform matrices to avoid drift and desynchronization across clients. (source: wiki/sources/descriptions/drakestapleton__omega-lockstep.md)

## Role in the README map

Listed under **Anti-Cheat** and **Game Network** as a zero-rootkit user-space game anti-cheat and bit-exact deterministic multiplayer lockstep engine leveraging cryptographic commitments to prevent memory tampering, speedhacks, and teleportation. (source: wiki/sources/descriptions/drakestapleton__omega-lockstep.md)

## Links

- Repo: https://github.com/drakestapleton/omega-lockstep

## Related

[[overviews/anti-cheat]] · [[overviews/game-network]]
