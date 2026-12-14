---
title: CrossGuard
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/vibecodrr__crossguard.md
updated: 2026-12-14
confidence: high
---

# CrossGuard

**CrossGuard** (`vibecodrr/crossguard`) is a unified, server-side anti-cheat system designed specifically to detect, investigate, and prevent unfair gameplay across **Minecraft Java** and **Bedrock Edition** servers. Developed with crossplay networks in mind, it ensures full compatibility with integration platforms such as **GeyserMC** and **Floodgate**. (source: wiki/sources/descriptions/vibecodrr__crossguard.md)

README category: Anti Cheat / game:minecraft.

## Core Features

- **Crossplay Compatibility:** Seamlessly supports Minecraft Java and Bedrock crossplay networks by integrating with platforms like GeyserMC and Floodgate. (source: wiki/sources/descriptions/vibecodrr__crossguard.md)
- **Robust Detection Engine:** Employs precise detection mechanisms to identify and block exploits, including combat hacks, movement modifications, camera hacks, item duplication, and packet manipulation. (source: wiki/sources/descriptions/vibecodrr__crossguard.md)
- **Administration & Moderation:** Provides server staff with live detection alerts, unified moderation commands, and player account holds to facilitate active investigation and response. (source: wiki/sources/descriptions/vibecodrr__crossguard.md)
- **Competitive Focus:** Built for public, competitive multiplayer environments that require automated, high-performance checks to enforce fair play without impacting legitimate players. (source: wiki/sources/descriptions/vibecodrr__crossguard.md)

## Positioning

CrossGuard occupies a crucial niche in the Minecraft server ecosystem by bridging the gap between Java and Bedrock detection rules. Because Bedrock and Java client physics and packet structures differ drastically, standard anti-cheats often struggle with Bedrock players on Geyser/Floodgate networks. CrossGuard joins other crossplay-conscious solutions like [[bedrockguard]] (PacketEvents + Floodgate-linked movement/combat checks) and [[astrox-anticheat]] (GeyserMC extension Bedrock AC with Netty intercepts) to deliver robust, multi-platform server protection.

## Peers

[[bedrockguard]] · [[astrox-anticheat]] · [[chaos-anti-cheat]] · [[argus-minecraft-anticheat]] · [[overviews/anti-cheat]]
