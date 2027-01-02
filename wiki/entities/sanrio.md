---
title: Sanrio
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/2fazx__sanrio.md
updated: 2027-01-02
confidence: medium
---

# Sanrio

**Sanrio** (2fazx/sanrio) is a server-side Minecraft anti-cheat plugin written in Java 21. It supports Bukkit-family servers such as Paper, Spigot, Purpur, and Folia, as well as hybrid modded servers, and is aimed at server owners and moderation teams. (source: wiki/sources/descriptions/2fazx__sanrio.md)

## Detection and enforcement

- **Checks:** Version-aware checks cover movement, combat, world interaction, and inventory behavior.
- **Verdicts:** A local deterministic review engine combines the evidence into explainable risk verdicts.
- **Enforcement:** Owners choose between automatic bans and referrals for staff review. Automatic bans require high risk backed by several strong categories of evidence.
- **Safeguards:** Additional safeguards account for lag and highly skilled players.

(source: wiki/sources/descriptions/2fazx__sanrio.md)

## Staff tooling

| Component | Role |
|-----------|------|
| **In-game staff panel** | Staff access from within the game |
| **Self-hosted web console** | Evidence review with 3D replays of flagged moments |
| **Desktop app** | Electron app written in JavaScript for managing multiple servers |
| **Proxy bridges** | Optional BungeeCord and Velocity bridges for sharing bans across a network |

(source: wiki/sources/descriptions/2fazx__sanrio.md)

## Positioning

Sanrio is listed under **Anti Cheat / Open Source Anti Cheat System**. Other Bukkit-family anti-cheat plugins include [[argus-ac]], which also covers movement, combat, and world checks with replay support, and [[cklsit-advanced-anticheat]], which also syncs bans across servers. [[amber-replay]] offers comparable 3D browser replays for Paper servers. For background on latency compensation and enforcement ladders, see [[minecraft-anticheat-docs]].

## Links

- Repo: https://github.com/2fazx/sanrio

## Related

[[overviews/anti-cheat]] · [[concepts/detector-operations]] · [[argus-ac]] · [[cklsit-advanced-anticheat]] · [[amber-replay]] · [[minecraft-anticheat-docs]]
