---
title: SimpleAntiCheat
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/IMJNMHTODRLA__SimpleAntiCheat.md
updated: 2026-12-13
confidence: high
---

# SimpleAntiCheat

**SimpleAntiCheat** (IMJNMHTODRLA) is a lightweight, server-side Minecraft anti-cheat plugin written in Kotlin, specifically designed for Spigot and Paper servers. It intercepts packet-level player position updates to detect and mitigate horizontal and vertical movement exploits (e.g., flight and speed hacking). By leveraging the PacketEvents API, the plugin captures and validates player position telemetry, logging infractions in real time and automatically executing setbacks to reset offenders to their last known legitimate coordinates. (source: wiki/sources/descriptions/IMJNMHTODRLA__SimpleAntiCheat.md)

## Key Features

- **Packet-Level Interception** — Uses the PacketEvents API to capture low-level position packets directly, ensuring precise validation.
- **Movement Checks** — Implements modular detectors for vertical and horizontal movement exploits.
- **Automated Mitigation** — Applies server-side setbacks (rubberbanding) to reset cheating players' coordinates to their last safe position.
- **Violation Logging** — Features real-time logging of movement violations for server administrators.

Developed as a lightweight, drop-in utility for administrators seeking deterministic movement protection without high resource overhead.

## Peers

[[linga-anticheat-system]] · [[chaos-anti-cheat]] · [[gediaoac]] · [[argus-minecraft-anticheat]] · [[movecheck]]

## Links

- Repo: https://github.com/IMJNMHTODRLA/SimpleAntiCheat

## Related

[[overviews/anti-cheat]] · [[concepts/detector-operations]]
