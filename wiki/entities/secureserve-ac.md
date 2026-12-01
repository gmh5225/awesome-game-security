---
title: SecureServe-AC
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/peleg-development__SecureServe-AC.md
updated: 2026-12-01
confidence: medium
---

# SecureServe-AC

Free, open-source **FiveM** anti-cheat **resource** (peleg-development) that detects and blocks common client and server exploits on community and roleplay hosts. Primary implementation is **Lua** as paired client and server CitizenFX modules, with a **React** and **TypeScript** ingame admin panel for moderation, bans, and live player oversight. Licensed **AGPL** for self-hosted deployment rather than managed commercial AC. (source: wiki/sources/descriptions/peleg-development__SecureServe-AC.md)

## Detection surface

**Client** monitors typical executor and mod-menu abuse: god mode, noclip, freecam, weapon and damage tampering, and related GTA V trainer behaviors.

**Server** blocks unauthorized entity spawning, explosion abuse, resource injection, and other FiveM-specific exploit patterns.

## Operations

Centralized configuration, configurable enforcement actions, optional **Discord webhooks**, and a companion **keep-alive** resource to harden day-to-day server operations against menus and executors.

## Audience

Targets **FiveM server administrators and developers** who want AGPL-licensed, self-hosted game security in the same niche as community Lua resources such as [[fireac]] and [[dead-anticheat]], with an ingame React admin panel instead of a separate web stack.

## Links

- Repo: https://github.com/peleg-development/SecureServe-AC

## Related

[[fireac]] · [[dead-anticheat]] · [[phoenix-ac]] · [[fivem-backdoor-scanner]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]