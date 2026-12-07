---
title: omp-aegis
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/RaihanPrnwd__omp-aegis.md
  - wiki/sources/README-categories.md
updated: 2026-12-04
confidence: medium
---

# omp-aegis

**omp-aegis** (RaihanPrnwd/omp-aegis) is a drop-in **server-side** anti-cheat **Pawn include** and optional **filterscript** for **open.mp** and **San Andreas Multiplayer (SA:MP)** gamemodes. It centralizes cheat detection on the host without requiring client-side enforcement—contrasting with client–server stacks such as [[stp-vanguard]] and signature-oriented native components such as [[open.mp-anticheat]]. (source: wiki/sources/descriptions/RaihanPrnwd__omp-aegis.md)

## Four-layer stack

1. **Pawn.RakNet** — pre-engine RakNet **packet and RPC filtering**.
2. **samp-weapon-config** — authoritative **combat** and health/armour validation.
3. **ColAndreas** — map-accurate **movement and shooting** checks via raycasts.
4. **SKY** (legacy SA-MP builds, optional) — rate limiting and sync freezing.

## Protection modules

Twenty-six configurable modules cover aimbots, wallshots, teleports, money and weapon spoofing, packet floods, crashers, and related client abuses. **Strike counters** drive a graduated response ladder from warnings through kicks and bans—audit per-module thresholds before enabling unattended sanctions ([[detector-operations]]).

## Audience

Multiplayer server operators and gamemode developers who need layered, **server-authoritative** abuse detection on open.mp/SA-MP hosts. License: MIT.

## Links

- Repo: https://github.com/RaihanPrnwd/omp-aegis

## Related

[[open.mp-anticheat]] · [[pawnguard]] · [[stp-vanguard]] · [[wellsanticheat]] · [[detector-operations]] · [[overviews/anti-cheat]]