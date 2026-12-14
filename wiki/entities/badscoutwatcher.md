---
title: BadScoutWatcher
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/Amjad611__BadScoutWatcher.md
updated: 2026-12-14
confidence: high
---

# BadScoutWatcher

**BadScoutWatcher** is an open-source, client-side and host-side anti-cheat mod and security plugin for the multiplayer game PEAK. Implemented as a BepInEx plugin using C# and Harmony runtime patching, it aims to secure multiplayer lobbies by active monitoring, detection of unauthorized player actions, and mitigation of game-state tampering. (source: wiki/sources/descriptions/Amjad611__BadScoutWatcher.md)

## Core Capabilities

- **Lobby Security and Administration:** BadScoutWatcher operates directly within lobbies to detect common game exploits such as movement cheats, flight hacks, and item flooding. It provides host-level administrative controls, including automated kicking and banning configurations to maintain fair gameplay.
- **RPC Shielding:** The mod includes a robust RPC (Remote Procedure Call) shield that intercepts and validates remote game commands, preventing cheaters or griefers from executing malicious commands against the host or other clients.
- **Privacy Controls:** It features privacy enhancements like Steam ID scrambling, which helps protect players' identities from being tracked or exploited by malicious lobby hosts or players.
- **Monitoring and Auditing:** Features automated local logging with built-in privacy redaction to ensure debug and security events are logged without exposing sensitive player identifiers.
- **In-Game Overlay:** Provides an interactive in-game graphical user interface overlay for live configuration and real-time custom security status checks.

## Architecture & Integration

As a BepInEx-based C# mod, BadScoutWatcher leverages the Harmony library to dynamically patch game methods (hooking and detour execution) at runtime. By hooking crucial network, item generation, and position sync functions of the PEAK game client and host server, it performs real-time validation without requiring deep server-side access or kernel-level drivers.

## Links

- Repo: https://github.com/Amjad611/BadScoutWatcher

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[overviews/game-hacking]] · [[bepinex]]
