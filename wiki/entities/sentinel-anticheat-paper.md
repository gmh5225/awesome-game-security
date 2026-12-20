---
title: Sentinel Anti-Cheat (Paper)
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/Fokend__sentinel-anticheat.md
updated: 2026-12-19
confidence: high
---

# Sentinel Anti-Cheat (Paper)

**Sentinel Anti-Cheat (Paper)** (Fokend) is an open-source, lightweight, dependency-free server-side anti-cheat plugin designed for **Paper Minecraft** servers running on **Java 21**. It focuses on detecting exploits across combat, movement, and block-placement categories by employing tick-accurate grace handling and ping-compensated verification. Server administrators can monitor player telemetry and configure alert notifications using simple built-in command utilities. (source: wiki/sources/descriptions/Fokend__sentinel-anticheat.md)

Distinct from [[sentinel-anti-cheat]] (HEEAAP Windows usermode AC daemon), [[sentinel-anticheat]] (xCh4rL0ttEx Minecraft Bedrock JS scripting API), [[sentinel-anticheat-neoforge]] (Charlie328402 NeoForge Minecraft mod), and [[sentinel-anticheat-chess]] (chess integrity platform).

## Core Capabilities

- **Movement Verification**: Monitors for anomalous activities such as mid-air hovering and speed limit violations using tick-accurate grace handling.
- **Combat Protection**: Detects exploits like excessive reach.
- **World & Interaction Validation**: Prevents exploits such as block placement on non-existent support faces.
- **Telemetry & Alerts**: Provides simple built-in command utilities for server administrators to monitor player telemetry and configure alert notifications.

## Architecture

- **Server-Side Integration**: Runs as a Paper plugin on Java 21 without requiring client-side modifications.
- **Dependency-Free**: Extremely lightweight with zero external dependencies to simplify deployment.
- **Ping-Aware Verification**: Uses ping-compensated validation and grace periods to minimize false positives caused by network latency.

## Links

- Repo: https://github.com/Fokend/sentinel-anticheat

## Related

[[overviews/anti-cheat]] · [[overviews/game-hacking]] · [[sentinel-anticheat]] · [[sentinel-anticheat-neoforge]] · [[sentinel-anti-cheat]] · [[sentinel-anticheat-chess]] · [[linga-anticheat-system]] · [[chaos-anti-cheat]] · [[simple-anti-cheat]] · [[miniac-anticheat]]
