---
title: Anti-Cheat-Roblox
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/Hamaravil__Anti-Cheat-Roblox.md
updated: 2027-01-01
confidence: medium
---

# Anti-Cheat-Roblox

**Anti-Cheat-Roblox** (Hamaravil/Anti-Cheat-Roblox; described as Roblox Anti-Cheat V4) is a **server-side** anti-cheat toolkit for **Roblox** experiences. It is written in **Lua**, organized as **Rojo-compatible ModuleScripts** under **ServerScriptService**, and validates player actions on the server instead of trusting the client. (source: wiki/sources/descriptions/Hamaravil__Anti-Cheat-Roblox.md)

Listed under README **Anti Cheat / Open Source Anti Cheat System**. (source: wiki/sources/descriptions/Hamaravil__Anti-Cheat-Roblox.md)

## Detection surface

Server checks cover:

- Movement and teleport validation
- **RemoteEvent** rate limits and payload validation
- Server-authoritative **hitscan** weapons
- Combat range and line-of-sight damage rules
- Bounded economy transactions
- Optional **canary remotes** that flag reserved events

A central service records **per-player scores** and **in-memory evidence**. Detection thresholds and kick behavior are configurable and should be calibrated before enforcement. (source: wiki/sources/descriptions/Hamaravil__Anti-Cheat-Roblox.md)

## Enforcement

The toolkit is aimed at Roblox developers building anti-cheat into their games. The description states that no generic server check can prove every exploit, and that **human review should precede permanent bans**. Pair operational rollout with [[detector-operations]]: tune thresholds in a review-first posture before treating a score as grounds for a kick. (source: wiki/sources/descriptions/Hamaravil__Anti-Cheat-Roblox.md)

## Positioning

Sits with other server-authoritative Roblox Luau anti-cheat libraries such as [[acf]], [[roblox-server-guard]], [[simple-anticheat]], [[volcano-ac]], [[encryptic-roblox-anti-cheat]], [[cyrannus-vigil]], [[anticheat-dashboard]], and [[bloxdesk]]. Unlike client-side Roblox executor or overlay tooling, this project keeps authority on the game server.

## Links

- Repo: https://github.com/Hamaravil/Anti-Cheat-Roblox

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[detector-operations]] · [[acf]] · [[roblox-server-guard]] · [[simple-anticheat]] · [[volcano-ac]] · [[encryptic-roblox-anti-cheat]] · [[cyrannus-vigil]] · [[anticheat-dashboard]] · [[bloxdesk]] · [[cheeto]]
