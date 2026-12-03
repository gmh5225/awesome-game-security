---
title: Protegon
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/Brov3r__Protegon.md
updated: 2026-12-03
confidence: medium
---

# Protegon

**Protegon** (Brov3r) is a **server-side anti-cheat and hardening** plugin for **Project Zomboid** dedicated servers, shipped as a **Java** module for the **Avrix** loader. It intercepts and validates client traffic through a modular policy engine backed by **bytecode mixins**, without replacing vanilla faction behavior. (source: wiki/sources/descriptions/Brov3r__Protegon.md)

README category: Anti Cheat (Open Source Anti Cheat System).

## Validation surface

Policy modules cover combat and stat tampering, inventory and item transactions, faction and ticket abuse, client commands, and **packet rate limiting**. Optional **VPN lookups**, chat filtering (remote or bundled word lists), and per-recipient **privacy filters** for joins, safehouses, and world-map data reduce exploits and information leaks. (source: wiki/sources/descriptions/Brov3r__Protegon.md)

## Operations

Server operators configure punishments and staff bypass permissions in **YAML** and can route moderation alerts through **Discord webhooks**. Targets multiplayer PZ hosts that want layered exploit prevention on the dedicated-server authority model. (source: wiki/sources/descriptions/Brov3r__Protegon.md)

## Links

- Repo: https://github.com/Brov3r/Protegon

## See also

[[pz-devharness]] · [[guard-game]] · [[dead-anticheat]] · [[overviews/anti-cheat]] · [[overviews/game-engine]]