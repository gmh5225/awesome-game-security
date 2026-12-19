---
title: BLINK-Companion
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/account-IlIl__BLINK-Companion.md
updated: 2026-12-19
confidence: high
---

# BLINK-Companion

Framework-agnostic, server-side **FiveM** companion resource (account-IlIl) designed to log in-game security incidents and anti-cheat events for administrative review. Built primarily in **Lua**, it utilizes a purely event-driven architecture with zero tick loops to preserve server performance. (source: wiki/sources/descriptions/account-IlIl__BLINK-Companion.md)

## Key Features

- **Honeypots:** Honeypot events designed to catch menu executors attempting unauthorized executions.
- **Resource Lifecycle Monitoring:** Logs resource-stop actions, facilitating server-side anti-cheat correlation with client-side PC-check scan timelines.
- **Economy Anomaly Detection:** Detects suspicious financial or economic anomalies.
- **Vehicle Controls:** Implements vehicle-creation burst limits to prevent spawning exploits.

## Audience

Targets **FiveM server administrators and developers** who need a lightweight, server-side companion resource to aggregate security alerts and correlate them with forensic screenshare or PC-check tools like [[aeterna-rongroi]] or [[custos]].

## Links

- Repo: https://github.com/account-IlIl/BLINK-Companion

## Related

[[secureserve-ac]] · [[fireac]] · [[dead-anticheat]] · [[fivem-backdoor-scanner]] · [[aeterna-rongroi]] · [[overviews/anti-cheat]]
