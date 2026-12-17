---
title: Anti-Cheat SDK
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/djjrip__anti-cheat-sdk.md
updated: 2026-12-17
confidence: medium
---

# Anti-Cheat SDK

**Anti-Cheat SDK** (djjrip/anti-cheat-sdk) is an open-source, lightweight, user-space playtime verification and game-process detection SDK written in **Rust** for **Windows** and **macOS**. It is designed for esports and gaming platforms to prevent AFK fraud and idle reward farming through active foreground window focus checks and process list verification. (source: wiki/sources/descriptions/djjrip__anti-cheat-sdk.md)

## Core features

- **Process scanning & active-window tracking** — Native Win32 and macOS process enumeration alongside foreground window focus validation to ensure the game is actively running and currently focused.
- **Binary integrity verification** — FIPS 180-4 compliant SHA-256 validation of game and SDK binaries to detect patching or replacement.
- **Secure telemetry signing** — Cryptographically signs telemetry sessions via **HMAC-SHA256** to prevent session tampering, replay attacks, or forged uptime reporting.
- **C-FFI interface** — Exposes a standard C-compatible foreign function interface, enabling seamless integration into external launchers, esports reward tracking applications, and third-party game clients.

It targets esports tournament organizers, gaming platforms, and launcher developers who need lightweight, non-intrusive playtime auditing and basic process-level verification without resorting to kernel-level drivers.

## Links

- Repo: https://github.com/djjrip/anti-cheat-sdk

## Related

[[overviews/anti-cheat]] · [[detector-operations]] · [[strictly]] · [[aegis-log-sentinel]]
