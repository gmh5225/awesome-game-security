---
title: GlowAC
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/ostockhaus14-jpg__AntiCheat.md
updated: 2026-12-31
confidence: medium
---

# GlowAC

**GlowAC** ([ostockhaus14-jpg/AntiCheat](https://github.com/ostockhaus14-jpg/AntiCheat)) is a server-side anti-cheat and staff-moderation plugin for **Paper** Minecraft servers. It is packaged as **ModTools**, written in **Java 21** against the **Paper 1.21** API, and aimed at Minecraft staff who want conservative Bukkit/Paper heuristic detection rather than raw packet inspection. (source: wiki/sources/descriptions/ostockhaus14-jpg__AntiCheat.md)

The README **Anti Cheat / Open Source Anti Cheat System** listing describes server-side combat, movement, AutoTotem, and macro checks plus passive client brand/channel detection. (source: wiki/sources/descriptions/ostockhaus14-jpg__AntiCheat.md)

## Detection

Event-based behavioral checks cover combat, movement, building, and automation cheats such as **Reach**, **KillAura**, **Fly**, **Speed**, **Scaffold**, **AutoClicker**, **AimAssist**, **Timer**, and similar exploits. Detections go through a **violation-level manager** with staff alerts, optional cancellations, setbacks, and configurable punishments. (source: wiki/sources/descriptions/ostockhaus14-jpg__AntiCheat.md)

A passive **ModDetector** inspects client brand strings and announced plugin channels without probing the client. That observation-only client-identity lane sits beside heuristic plugins such as [[linga-anticheat-system]] and [[void-anticheat]], and next to ML combat stacks such as [[wardlyac]]. Pair with [[detector-operations]] when turning violation levels into staff action. (source: wiki/sources/descriptions/ostockhaus14-jpg__AntiCheat.md)

## Staff tools

Companion moderation covers bans, mutes, freezes, vanish, reports, nicknames, VPN checks, and **Simple Voice Chat** integration. Operators toggle and tune checks with in-game admin commands. (source: wiki/sources/descriptions/ostockhaus14-jpg__AntiCheat.md)

## Links

- Repo: https://github.com/ostockhaus14-jpg/AntiCheat

## Related

[[overviews/anti-cheat]] · [[detector-operations]] · [[wardlyac]] · [[linga-anticheat-system]] · [[void-anticheat]] · [[bs-anticheat]] · [[minecraft-anticheat-list]]
