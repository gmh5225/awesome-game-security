---
title: Aegis Anti-Cheat
kind: entity
topics: [anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/nikitaxyxz__aegis-anti-cheat.md
  - wiki/sources/README-categories.md
updated: 2026-12-02
confidence: medium
---

# Aegis Anti-Cheat

**Aegis** (nikitaxyxz/aegis-anti-cheat) is a **Windows x64** open anti-cheat stack pairing the **Aegis.sys** kernel driver with a user-mode policy service, a **C client SDK** for in-game integration, and a command-line control tool. The driver enforces process, thread, handle, and image-load guards—including **handle ACL filtering**—and runs kernel-side memory scanning, pattern matching, **SHA-256** integrity checks, and protection logic. The service bridges the driver through **IOCTLs** and **named pipes** under **INI-based** configurable policy; games link the client library to report events and receive enforcement decisions. Built with **CMake** and Visual Studio for authorized game-security engineering, anti-cheat research, and studying kernel-assisted cheat mitigation. Distinct from unrelated catalog entries [[aegis-ac]] (Minecraft), [[aegis-ac-fps]] (behavioural FPS telemetry), [[aegis-ac-cs2]] (CS2 server plugin), and [[aegis-log-sentinel]] (live-service log triage). (source: wiki/sources/descriptions/nikitaxyxz__aegis-anti-cheat.md)

## Architecture

| Layer | Role |
|-------|------|
| **Kernel (`Aegis.sys`)** | Process/thread/handle/image guards; handle ACL filtering; memory scan, patterns, SHA-256 integrity |
| **User-mode service** | IOCTL + named-pipe policy bridge; INI configuration |
| **Client SDK (C)** | In-game event reporting and enforcement callbacks |
| **CLI** | Operator control and configuration |

## Links

- Repo: https://github.com/nikitaxyxz/aegis-anti-cheat

## Related

[[overviews/anti-cheat]] · [[overviews/windows-kernel]] · [[concepts/kernel-callbacks]] · [[kernel-ac]] · [[verdict]] · [[core-ac]] · [[saturn-anti-cheat]] · [[win-kernel-telemetry]]