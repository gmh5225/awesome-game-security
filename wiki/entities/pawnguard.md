---
title: pawnguard
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/imtriplen__PawnGuard.md
  - wiki/sources/README-categories.md
updated: 2026-12-07
confidence: medium
---

# pawnguard

**PawnGuard** (imtriplen/PawnGuard) is a **server-authoritative** anti-cheat **Pawn include** for **open.mp** and **SA-MP-compatible** gamemodes. Gamemode authors add a single drop-in include without hand-wiring detection callbacks—the library hooks player callbacks via the **ALS hook pattern** after the open.mp include. (source: wiki/sources/descriptions/imtriplen__PawnGuard.md)

## Detection engine

A central engine assigns **53 numbered violation codes** with **per-code enforcement modes** from admin warnings through kicks and bans. **Anti-flood timing** limits alert spam when multiple checks fire in quick succession ([[detector-operations]]).

Checks cover:

- **Movement** — airbreak, flyhack, speedhack, teleport-style abuse
- **Combat** — silent aim, rapid fire, fake damage
- **Economy / inventory** — server-side money and weapon tracking
- **Connections** — per-IP connection flood limits

An optional **logging callback** lets operators forward violations to external databases for staff review or analytics.

## Positioning

Like [[omp-aegis]], PawnGuard is **server-only**—no client install—suited to roleplay or action hosts that want practical in-game cheat detection rather than a standalone client protector. Contrasts with client–server stacks such as [[stp-vanguard]] and native signature components such as [[open.mp-anticheat]].

## Links

- Repo: https://github.com/imtriplen/pawnguard

## Related

[[omp-aegis]] · [[open.mp-anticheat]] · [[stp-vanguard]] · [[detector-operations]] · [[overviews/anti-cheat]]