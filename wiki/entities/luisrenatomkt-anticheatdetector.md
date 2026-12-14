---
title: AntiCheatDetector (luisrenatomkt)
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/luisrenatomkt__AntiCheatDetector.md
updated: 2026-12-14
confidence: high
---

# AntiCheatDetector (luisrenatomkt)

**AntiCheatDetector** (`luisrenatomkt/AntiCheatDetector`) is a client-side **Minecraft mod** for the **Forge 1.8.9** platform designed to detect and flag player behaviors that are indicative of cheating in multiplayer environments. Written in Java, the mod functions entirely on the client side, allowing users or moderators to evaluate nearby players without relying on server-side logs or administration privileges. (source: wiki/sources/descriptions/luisrenatomkt__AntiCheatDetector.md)

README category: Anti Cheat / Open Source Anti Cheat System / game:minecraft.

## Core Mechanisms

- **Client-Side Modeling:** Operates entirely on the client side, building behavioral models of nearby players based on inbound server packets. (source: wiki/sources/descriptions/luisrenatomkt__AntiCheatDetector.md)
- **Multi-Threaded Analysis:** Performs packet listening and tick analysis on a separate execution thread to maintain client framerate and evaluate combat, movement, rotation, and building speeds. (source: wiki/sources/descriptions/luisrenatomkt__AntiCheatDetector.md)
- **Player Inspector:** Features an in-game GUI interface that allows users to select players, inspect their motion profiles, and view specific suspicion levels. (source: wiki/sources/descriptions/luisrenatomkt__AntiCheatDetector.md)
- **Configurable Thresholds:** Provides customizable threshold limits and decay parameters to fine-tune motion heuristics and adjust sensitivity to different gameplay contexts. (source: wiki/sources/descriptions/luisrenatomkt__AntiCheatDetector.md)
- **HUD Metrics:** Offers configurable HUD elements displaying real-time suspicion ratings and confidence scores for nearby players. (source: wiki/sources/descriptions/luisrenatomkt__AntiCheatDetector.md)

## Positioning

Unlike server-side Minecraft anti-cheat plugins like [[argus-minecraft-anticheat]], [[chaos-anti-cheat]], and [[nocheatplus]] that enforce spatial setbacks or outright bans, AntiCheatDetector is a **passive client-side observer** mod. It is designed specifically for Minecraft Forge 1.8.9, pairing with injectable passive runtimes like [[rain-injectable]] and client-side reporters like [[fasds-anti-cheat]] or [[iustitia]] to give players and moderators analytical awareness of cheat signatures from a spectator perspective.

## Peers

[[rain-injectable]] · [[fasds-anti-cheat]] · [[iustitia]] · [[argus-minecraft-anticheat]] · [[overviews/anti-cheat]]

## Links

- Repo: https://github.com/luisrenatomkt/AntiCheatDetector
