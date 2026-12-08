---
title: AmongShield Client
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/AmongShieldServer__AmongShield-Client.md
updated: 2026-12-08
confidence: medium
---

# AmongShield Client

**AmongShield Client** is a free, open-source **BepInEx 6** (IL2CPP) mod for the PC edition of **Among Us** that watches lobbies and matches for cheating behavior and privately alerts the local player when another participant does something a legitimate client cannot. Implemented in C# on .NET 6 with **Harmony** runtime patches, it inspects network traffic and game state without sending extra data or changing what other players see. (source: wiki/sources/descriptions/AmongShieldServer__AmongShield-Client.md)

Unlike most client anti-cheats that only help the host, it also works when joining someone else's lobby on official or custom servers—useful for players and researchers studying client-side game security in the Among Us modding ecosystem. Complements the vanilla-client **Impostor** community server [[among-shield]] (server-side decoys and kicks) and host-oriented BepInEx plugins such as [[among-us-anti-cheat]], [[au-anticheat]], [[amethyst-among-us]], and [[banmod]].

## Detection surfaces

- **Known cheat menus** — signatures and behavioral traces from public menu ecosystems.
- **Movement abuse** — speed hacks, teleports, and related kinematic violations.
- **Role and task integrity** — impossible role abilities, fake or instant tasks.
- **Chat and meeting abuse** — message abuse and host-only violations (e.g. dead-player votes, crewmate sabotage).
- **Confidence and enforcement** — tiered confidence levels; optional host kick or ban; persistent watch list; **JSONL** evidence logging.

## Links

- Repo: https://github.com/AmongShieldServer/AmongShield-Client (GPL-3.0)

## Related

[[among-shield]] · [[among-us-anti-cheat]] · [[au-anticheat]] · [[amethyst-among-us]] · [[banmod]] · [[bepinex]] · [[il2cpp]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]