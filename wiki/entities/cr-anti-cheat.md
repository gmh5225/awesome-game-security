---
title: CrAntiCheat
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/xieryzen__CrAntiCheat.md
updated: 2026-12-19
confidence: high
---

# CrAntiCheat

**CrAntiCheat** (xieryzen/CrAntiCheat) is a lightweight, standalone, and dependency-free anti-cheat plugin written in Java. It is designed to monitor movement and melee combat on Minecraft Java Edition RPG and roleplay servers running Paper. The plugin is built specifically to integrate smoothly with custom skill and pet plugins, which traditionally trigger false positives on generic anti-cheat systems. (source: wiki/sources/descriptions/xieryzen__CrAntiCheat.md)

## Detection Stack

- **Movement Heuristics** — Detects and blocks exploits such as flying and teleportation. Features setback corrections and auto-freeze mechanisms to manage violating players.
- **Combat Heuristics** — Identifies and blocks melee exploits, including excessive attack reach, killauras, and aim locking.
- **Auxiliary Security Features** —
  - **Pre-login Antibot** — Provides pre-login rate-limiting protection to block botting attempts.
  - **Ray-Traced Freecam Prevention** — Restricts client-side freecam exploitation.
  - **Visual ESP Hiding** — Mitigates entity ESP hacks.
  - **X-Ray Masking** — Employs chunk-level obfuscation to conceal buried ores from client-side X-ray modifications, similar to mechanisms in [[shieldguard-anticheat]].

## Administration & Tools

- **Graphical Configuration Menu** — In-game interface for administrators to adjust heuristic check parameters and toggle modules dynamically.
- **Local Moderation & Spectating** — Includes administrative moderation commands and specialized spectator modes for server staff.

## Links

- Repo: https://github.com/xieryzen/CrAntiCheat

## Related

[[overviews/anti-cheat]] · [[overviews/game-hacking]] · [[detector-operations]] · [[zyven-anticheat]] · [[shieldguard-anticheat]]
