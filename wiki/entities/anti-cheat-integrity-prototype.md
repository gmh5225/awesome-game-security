---
title: Anti-Cheat Integrity Prototype
kind: entity
topics: [anti-cheat, reverse-engineering, windows-kernel]
sources:
  - wiki/sources/descriptions/Fakih-Hamid__anti-cheat-integrity-prototype.md
updated: 2026-12-06
confidence: medium
---

# Anti-Cheat Integrity Prototype

**Anti-Cheat Integrity Prototype** (Fakih-Hamid) is a Windows **console application** that **externally** monitors a selected game or process for code injection and module tampering **without modifying the target**. Implemented in **C++20** with **CMake** (Visual Studio or MinGW-w64), it uses Win32 APIs including `VirtualQueryEx`, `ReadProcessMemory`, `EnumProcessModules`, and `WinVerifyTrust`. (source: wiki/sources/descriptions/Fakih-Hamid__anti-cheat-integrity-prototype.md)

## Behavior

A background thread periodically snapshots target memory, flags **writable-and-executable** regions, matches executable pages against an **extensible text-based signature database**, and verifies loaded modules via **Authenticode**. Findings roll up into a human-readable **cheat verdict**. **GoogleTest** covers the scanner, detector, and integrity logic offline.

## Use cases

Game security research, anti-cheat prototyping, and learning how **client-side integrity checks** can run from an **out-of-process** monitor rather than inside the protected game.

## Links

- Repo: https://github.com/Fakih-Hamid/anti-cheat-integrity-prototype

## Related

[[basic-anti-cheat]] · [[anticheat-poc]] · [[anti-cheat-testing-framework]] · [[faultline]] · [[xmalhunter]] · [[overviews/anti-cheat]]