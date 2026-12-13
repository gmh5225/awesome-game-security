---
title: gediaoAC
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/ggb7891666__gediaoAC.md
  - wiki/sources/README-categories.md
updated: 2026-12-13
confidence: medium
---

# gediaoAC

**gediaoAC** (ggb7891666/gediaoAC) is a lightweight, server-side anti-cheat plugin designed for **Minecraft 1.8.8 Spigot** servers. Written in **Java**, it specifically targets Hacker-versus-Hacker (HvH) gameplay by enforcing basic order through targeted packet and player action checks rather than aiming for comprehensive coverage. (source: wiki/sources/descriptions/ggb7891666__gediaoAC.md)

README category: Anti Cheat / game:minecraft.

## Detection and Mitigation

Instead of imposing outright kicks or bans, gediaoAC focuses on active mitigation and feedback-based corrections.

- **Netty Packet Interception:** Intercepts raw network packets using Netty to identify abnormal structures, packet timer exploits, and velocity/knockback modifications.
- **Combat Validation:** Monitors player attacks for excessive clicks-per-second (CPS) and illegitimate reach, canceling illegal attack events directly on the server.
- **Movement Checks:** Flags extreme teleports, abnormal speeds, and flight, applying customizable spatial setbacks to the player's position.

## Positioning

Designed specifically as an administrative utility for dedicated HvH or competitive Minecraft communities. Rather than acting as an automated gatekeeper that bans players, it works as a customizable threshold manager that cancels illicit combat events and resets illegal movement packages, sitting beside similar lightweight Paper/Spigot heuristic solutions like [[void-anticheat]], [[umbraac]], and [[linga-anticheat-system]].

## Links

- Repo: https://github.com/ggb7891666/gediaoAC

[[void-anticheat]] · [[umbraac]] · [[linga-anticheat-system]] · [[overviews/anti-cheat]] · [[detector-operations]]
