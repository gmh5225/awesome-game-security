---
title: MiniAC
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/JPalgo__miniac-anticheat.md
updated: 2026-12-15
confidence: high
---

# MiniAC

**MiniAC** (JPalgo/miniac-anticheat) is an experimental, server-side anti-cheat plugin developed for **Minecraft Paper** servers. Written in Java, the project serves as an educational resource and sandbox experiment for developers interested in Minecraft game security, combat validation, and packet analysis. (source: wiki/sources/descriptions/JPalgo__miniac-anticheat.md)

README category: Anti Cheat / Open Source Anti Cheat System / game:minecraft.

## Core Features

- **Vanilla Physics Prediction:** Analyzes player packets and validates in-game movement by comparing client inputs against predicted vanilla physics models to detect exploits such as fly and speed hacks. (source: wiki/sources/descriptions/JPalgo__miniac-anticheat.md)
- **Netty Packet Guard:** Features a Netty pipeline handler to intercept and evaluate packet sequence timing, protecting the server against packet manipulation. (source: wiki/sources/descriptions/JPalgo__miniac-anticheat.md)
- **Exploit Detection:** Provides specialized heuristics to identify a range of common cheats including fly, speed, reach, KillAura, and autoclickers. (source: wiki/sources/descriptions/JPalgo__miniac-anticheat.md)

## Positioning

MiniAC provides an educational sandbox for Minecraft packet interception and physics prediction. It stands alongside other open-source Paper/Spigot anti-cheat implementations such as [[chaos-anti-cheat]] (raycast FreeCam and invisible bots), [[simple-anti-cheat]] (packet-level coordinate setbacks), and [[gediaoac]] (Netty packet interception and mitigation) within the Minecraft server security ecosystem.

## Peers

[[chaos-anti-cheat]] · [[simple-anti-cheat]] · [[gediaoac]] · [[argus-minecraft-anticheat]] · [[overviews/anti-cheat]]
