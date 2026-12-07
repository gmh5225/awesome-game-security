---
title: Crab Game Server Emulator
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/rkallwei__crab-game-server-emulator.md
  - wiki/sources/README-categories.md
updated: 2026-12-07
confidence: medium
---

# Crab Game Server Emulator

**CrabGameServerEmulator (CGSE)** (rkallwei/crab-game-server-emulator) is a community **server-authoritative** multiplayer backend for **Crab Game** (Steam build **1.362**), built to replace abandoned official networking that leaves players exposed to **remote denial-of-service** and **crash exploits** from malformed packets on legacy peer networking. (source: wiki/sources/descriptions/rkallwei__crab-game-server-emulator.md)

## Architecture

- **Host** — C# on **.NET 8**; custom **TCP-framed** control protocol; standalone process for sessions and lobbies.
- **Persistence** — **SQLite** via Entity Framework Core for player identity and cosmetic entitlements.
- **Client bridge** — optional **BepInEx 6** **IL2CPP** plugin for authentication and future in-game packet bridging ([[bepinex]], [[il2cpp]]).
- **Relay** — opaque game-packet relay with **host authority** and **rate limiting**; metadata inspection tooling; synthetic integration tests for control plane and relay paths.
- **Research** — extensive architecture and security documentation on protocol behavior and hardening patterns.

The project does **not** modify retail game binaries or bypass **Steam ownership** checks; it targets developers studying game networking, **Steamworks replacement** patterns, and hardening **legacy Unity multiplayer** after official service abandonment.

## Positioning

Defensive **Game Network** reference beside general backends such as [[aurix-net]] and protocol-hardened dedicated hosts such as [[tshock]] (Terraria Bouncer packet guards). Contrasts with cheat clients—CGSE is community infrastructure to keep a title playable safely.

## Links

- Repo: https://github.com/rkallwei/crab-game-server-emulator

## Related

[[aurix-net]] · [[tshock]] · [[bepinex]] · [[il2cpp]] · [[cheat-attack-surface]] · [[overviews/anti-cheat]] · [[overviews/game-engine]]