---
title: GTAG Anti-Enhancement
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/khshaikh123__gtag-anti-enhancement.md
  - wiki/sources/README-categories.md
updated: 2026-12-01
confidence: medium
---

# GTAG Anti-Enhancement

**GTAG Anti-Enhancement** ([khshaikh123/gtag-anti-enhancement](https://github.com/khshaikh123/gtag-anti-enhancement)) is a **server-authoritative anti-cheat library** for **Unity VR** titles that use physics-based **gorilla locomotion**—arm climbing, grappling, and momentum swings. Plain **C#** with no runtime dependencies; the server validates reported player state using sample-based checks for speed, teleport, fly, gravity, velocity, noclip, and related abuse, with per-player network tolerances and graduated warnings, kicks, and bans. (source: wiki/sources/descriptions/khshaikh123__gtag-anti-enhancement.md)

## Detection model

History buffers and **ballistic movement modeling** drive verdicts rather than single-frame thresholds. Config carries an **integrity hash**; transport can reject **replay** and **stale** packets. Operators tune tolerances for latency before enabling unattended sanctions.

## Integration

Abstract interfaces decouple **network transport** and **ban persistence** from detection logic so hosted games can pair the library with arbitrary multiplayer stacks. Ships with extensive **NUnit** tests and optional **PowerShell** setup tooling on Windows.

## Audience

Unity VR hosts and fan-game operators who need a dedicated **movement-validation layer** on custom dedicated servers—complementary to Android standalone stacks such as [[sonekk-anticheat]] and client-side host mods such as [[among-us-3d-vr-anticheat]].

## Links

- Repo: https://github.com/khshaikh123/gtag-anti-enhancement

## Related

[[sonekk-anticheat]] · [[among-us-3d-vr-anticheat]] · [[guard-game]] · [[gamedev-anticheat]] · [[detector-operations]] · [[overviews/anti-cheat]] · [[overviews/game-engine]]