---
title: "Elements: ShieldWall"
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/TAC5-Studios__Elements-ShieldWall.md
updated: 2026-12-19
confidence: high
---

# Elements: ShieldWall

**Elements: ShieldWall** is an open-source, server-side anti-cheat mod designed specifically for **NeoForge 1.21.1 Minecraft** servers. Built to protect multiplayer gameplay from malicious modifications, movement exploits, combat hacks, and packet manipulation, it operates entirely on the server without requiring any client-side software. (source: wiki/sources/descriptions/TAC5-Studios__Elements-ShieldWall.md)

## Key Features

- **Server-Side Verification**: Runs extensive checks across player movement, combat (KillAura, reach, etc.), world interactions, illegal items, and packet rates.
- **Latency Compensation**: Implements advanced lag and latency compensation via custom transaction pings, ensuring lagging players do not trigger false-positive violations.
- **Adaptive Parameter Gating**: Automatically adapts check parameters and thresholds based on server-side mod attributes, equipped gear, and active status effects.
- **Join-Time Safeguards**: Performs VPN detection and automatic approved-mod cross-checking against the Modrinth and CurseForge APIs.
- **Staff Controls**: Includes a secure staff login guard requiring PIN verification, as well as a dedicated web interface for server administrators to audit and manage infraction records.

Developed in **Java 21** and built using **Gradle**, Elements: ShieldWall is tailored for modern server operators who want robust fair-play enforcement without requiring client-side installations. (source: wiki/sources/descriptions/TAC5-Studios__Elements-ShieldWall.md)

## Links

- Repo: https://github.com/TAC5-Studios/Elements-ShieldWall (Server-side movement, combat, world, and packet anti-cheat system for NeoForge 1.21.1)

## Related

[[concepts/detector-operations]] · [[overviews/anti-cheat]] · [[minecraft-anticheat-docs]] · [[windfall-anticheatf]] · [[argus-minecraft-anticheat]] · [[crossguard]]
