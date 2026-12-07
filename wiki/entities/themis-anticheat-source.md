---
title: Themis AntiCheat (source)
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/itz-intellij__ThemisAntiCheat-Source-.md
updated: 2026-12-07
confidence: medium
---

# Themis AntiCheat (source)

**Themis** (itz-intellij/ThemisAntiCheat-Source-) is a **free server-side anti-cheat plugin** for **Minecraft Paper/Spigot** operators. This repository ships **recovered / deobfuscated Java source** (JDK **21**, **Gradle**, shadow JAR bundling **PacketEvents** for network packet analysis) so admins and researchers can read how checks and punishments are implemented. **ACF**-based admin commands, optional **Floodgate** and **PlaceholderAPI** hooks, and a small **public API** with event hooks let other plugins react to flags.

Detection modules cover **horizontal and vertical movement**, **boat** and **elytra** flight with **predicted motion**, **combat reach**, **illegal or spoofed packets**, and **client tick-rate** anomalies. Per-player **violation scoring**, **TPS** and **ping** gates, and configurable **punishments** or notification commands round out the operator surface. Suited to protected survival or minigame worlds and to studying readable **Minecraft server anti-cheat** design beside prediction stacks such as [[grim]] and heuristic Paper plugins such as [[guardx]]. (source: wiki/sources/descriptions/itz-intellij__ThemisAntiCheat-Source-.md)

## Links

- Repo: https://github.com/itz-intellij/ThemisAntiCheat-Source-

## Related

[[guardx]] · [[grim]] · [[fox-addition]] · [[minecraft-anticheat-list]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]