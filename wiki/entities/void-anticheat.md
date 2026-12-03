---
title: Void Anti Cheat
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/voidcat14__void-anticheat.md
  - wiki/sources/README-categories.md
updated: 2026-12-03
confidence: medium
---

# Void Anti Cheat

**Void Anti Cheat** (voidcat14/void-anticheat) is a lightweight **Minecraft Paper** (and DivineMC-compatible) **server-side** anti-cheat plugin written in **Java** with **Maven** against the Paper API. It watches Bukkit player events and flags suspicious movement, combat, and input patterns through configurable heuristics—not a client-mod or kernel stack. README category: Anti Cheat / game:minecraft. (source: wiki/sources/descriptions/voidcat14__void-anticheat.md)

## Detection stack

- **Movement:** horizontal and vertical speed thresholds.
- **Combat:** attack reach distance; high click-rate (swing) limits.
- **World:** optional scaffold-placement pattern check.

Violations accumulate per player; operators tune thresholds against lag and normal survival mechanics.

## Staff / enforcement

Permission-gated commands cover help, checks, per-player info, alerts, verbose logging, and config reload. Failed checks route to **staff chat alerts** by default—**no automatic punishment** unless operators wire sanctions externally. Trusted players can hold bypass permissions.

## Positioning

Advisory, alert-first Paper heuristics for SMP hosts who want a tunable evidence foundation beside sanction-capable Bukkit peers such as [[bloon-anti-cheat]] and [[lavaguard-ac]], and lighter than PacketEvents-heavy stacks such as [[h-ac]], [[bs-anticheat]], and [[virgola-anticheat]].

## Links

- Repo: https://github.com/voidcat14/void-anticheat

[[bloon-anti-cheat]] · [[lavaguard-ac]] · [[h-ac]] · [[detector-operations]] · [[overviews/anti-cheat]]