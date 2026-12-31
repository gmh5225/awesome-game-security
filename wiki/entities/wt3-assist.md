---
title: WT3 Assist
kind: entity
topics: [cheat, game-hacking, game-engine]
sources:
  - wiki/sources/descriptions/imjustahater__wt3-assist.md
updated: 2026-12-31
confidence: medium
---

# WT3 Assist

**WT3 Assist** (imjustahater/wt3-assist) is an internal cheat plugin for the Unity 5.5 Mono title *War Trigger 3*. It loads through [[bepinex|BepInEx]] 5 and is implemented in C# with Harmony runtime patches. The in-game overlay covers ESP, aim assistance, weapon modifiers, and movement cheats. (source: wiki/sources/descriptions/imjustahater__wt3-assist.md)

Combat and session reports succeed because the game trusts the client for damage and player state. Additional tooling addresses the master-server protocol, account and hardware-identity handling, and suppression of local anti-cheat reporting and ban or kick responses. README lists the repo under Cheat / Debugging. (source: wiki/sources/descriptions/imjustahater__wt3-assist.md)

## Research value

The project is useful for studying abandoned Unity multiplayer games, [[concepts/cheat-attack-surface|client-authoritative networking]], BepInEx and Harmony instrumentation, and how weak server authorization enables both gameplay cheats and protocol abuse. Sibling Unity Mono internals include [[lc-hax]] (Lethal Company Harmony injection) and other BepInEx-hosted plugins. (source: wiki/sources/descriptions/imjustahater__wt3-assist.md)

## Architecture

| Component | Role |
|-----------|------|
| BepInEx 5 host | Loads the managed plugin into the Unity Mono process |
| C# / Harmony patches | Runtime instrumentation of gameplay and session logic |
| In-game overlay | ESP, aim assistance, weapon modifiers, movement cheats |
| Client-trusted reports | Combat and session claims accepted because the server trusts the client |
| Identity / protocol tooling | Master-server, account, hardware-identity, and local ban/kick handling |

## Links

- Repo: https://github.com/imjustahater/wt3-assist

## Related

[[bepinex]] · [[lc-hax]] · [[cu-trainer]] · [[concepts/cheat-attack-surface]] · [[concepts/hwid-spoofing]] · [[overviews/cheat]] · [[overviews/game-hacking]] · [[overviews/game-engine]]
