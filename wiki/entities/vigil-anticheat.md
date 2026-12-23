---
title: Vigil Anti-Cheat
kind: entity
topics: [anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/hackermen0__vigil-anticheat.md
updated: 2026-12-23
confidence: medium
---

# Vigil Anti-Cheat

**Vigil Anti-Cheat** (hackermen0/vigil-anticheat) is an educational, Windows-based kernel-mode anti-cheat framework written in C and C++. Designed as a learning resource and reference implementation for game security, anti-cheat engineering, and Windows driver development, the project orchestrates defensive layers across a WDM kernel driver, a SYSTEM service, and an unprivileged launcher. (source: wiki/sources/descriptions/hackermen0__vigil-anticheat.md)

Distinct from [[vigil]] (TOSTcRa Rust eBPF Linux-native AC) and [[vylorq-vigil]] (Vigil Fabric server-side Minecraft AC).

## Defensive Layers

- **Handle Protection** — Restricts unauthorized process handle access using Windows kernel object callbacks (`ObRegisterCallbacks`). (source: wiki/sources/descriptions/hackermen0__vigil-anticheat.md)
- **Injection & Memory Monitoring** — Employs active memory scanning to identify manual-mapping fingerprints and injection attempts. (source: wiki/sources/descriptions/hackermen0__vigil-anticheat.md)
- **Vulnerable Driver Blocklist** — Integrates a driver blocklist to block known vulnerable signed drivers commonly used in BYOVD attacks. (source: wiki/sources/descriptions/hackermen0__vigil-anticheat.md)
- **Process Telemetry & Heartbeats** — Utilizes process telemetry, decoy honeypots, code integrity checks, and a named-pipe heartbeat chain to detect and prevent unauthorized tampering. (source: wiki/sources/descriptions/hackermen0__vigil-anticheat.md)

## Links

- Repo: https://github.com/hackermen0/vigil-anticheat

## Related

[[kernel-callbacks]] · [[byovd]] · [[sentinelac]] · [[anticheat-driver]] · [[core-ac]] · [[overviews/anti-cheat]] · [[overviews/windows-kernel]]
