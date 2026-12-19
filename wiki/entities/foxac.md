---
title: FoxAC
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/korpys667__FoxAC.md
updated: 2026-12-19
confidence: high
---

# FoxAC

**FoxAC** (korpys667/FoxAC) is an open-source, AI-powered combat anti-cheat plugin designed for Minecraft servers running **Paper** or **Folia**. The system utilizes **machine learning models** via an official hosted API to analyze player mouse movements, allowing it to effectively detect combat hacks such as killaura and aim assist. (source: wiki/sources/descriptions/korpys667__FoxAC.md)

## Key Features

- **Mouse Movement Analysis** — Uses hosted machine learning models via an official API to analyze player input telemetry for combat hack signatures (killaura, aim assist).
- **Kotlin Integration** — Written in Kotlin, hooking into packet-level networking libraries and server frameworks such as **WorldGuard**.
- **Storage Backends** — Supports persistent logging and statistics via database backends including **SQLite** and **MariaDB**.
- **Customizable In-game HUDs** — Real-time security data and alerts can be monitored directly in-game through action bars, boss bars, and sidebars.

## Relationship with MKAC

Both **FoxAC** and [[mkac]] are developed by `korpys667` for **Paper** and **Folia** Minecraft servers, utilizing Kotlin/Java and hosted APIs to apply machine learning to player combat movement telemetry (killaura and aim-assist). FoxAC represents a continuation of this AI-powered combat detection paradigm for authoritative Java servers.

## Links

- Repo: https://github.com/korpys667/FoxAC

## Related

[[overviews/anti-cheat]] · [[overviews/game-hacking]] · [[ai-aimbot-detection]] · [[detector-operations]] · [[mkac]] · [[mlanticheat]] · [[minecraft-anti-cheat]]
