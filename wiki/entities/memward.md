---
title: MemWard
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/amandykovxd__memward.md
updated: 2026-12-11
confidence: high
---

# MemWard

**MemWard** is a client-side anti-tamper and security library designed to protect Unity and C# games from casual cheating and memory manipulation (source: wiki/sources/descriptions/amandykovxd__memward.md). It provides dynamic variable masking, secure local save capabilities, and speedhack detection mechanisms reporting to a unified detection API.

## Core Features

- **Memory Value Masking (Protected Memory Value Types):** Masks variables in memory using dynamic, per-instance keys and checksums to detect and defeat memory scanners (such as Cheat Engine) attempting to find or alter value locations.
- **HMAC-SHA256 Authenticated Save Store:** Provides an authenticated key-value store for local saves to prevent offline file tampering or unauthorized local state modification.
- **Clock-Ratio Speedhack Detection:** Monitors timing manipulation to prevent speedhacks and client-side clock acceleration/deceleration.
- **Unified Detection API:** Centralizes all tamper and speedhack detection events into a single API, enabling game developers to easily log, report, or trigger custom anti-cheat responses.

## Positioning

MemWard belongs in **Anti-Cheat > Protection Techniques > Code Integrity / Encrypt Variable** and **Game Engine > Game Engine Plugins > Unity Engine Plugins**. It serves as an open-source, client-side toolkit for Unity and C# developers to deter memory manipulation and basic cheating attempts.

## Links

- Repo: https://github.com/amandykovxd/memward

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[overviews/game-hacking]] · [[concepts/detector-operations]]
