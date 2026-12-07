---
title: Adam
kind: entity
topics: [game-hacking, graphics-api]
sources:
  - wiki/sources/descriptions/SweatyHutJr__Adam.md
updated: 2026-12-07
confidence: medium
---

# Adam

Windows internal Counter-Strike 2 cheat (C++; Visual Studio injectable DLL). A background thread drives gameplay features while the DLL attaches to the game process. Game state is read and written through `client.dll` using cs2-dumper-style offset and schema headers; an updater resolves the client module and refreshes local player, entity list, and view data. Combat and movement features include aimbot, triggerbot, anti-aim, bunny hop, FOV changes, third-person camera, and a radar overlay (ESP/skeleton per README tag). MinHook installs detours for anti-aim and third-person; Dear ImGui on DirectX 11 provides a tabbed in-game configuration menu. Useful for game security researchers, anti-cheat engineers, and reverse engineers studying internal CS2 cheat design, memory abuse patterns, and hook-based manipulation. (source: wiki/sources/descriptions/SweatyHutJr__Adam.md)

## Links

- Repo: https://github.com/SweatyHutJr/Adam

## Related

[[overviews/game-hacking]] · [[overviews/graphics-api]] · [[asphyxia-cs2]] · [[rabsztyncc-cs2-internal]] · [[cs2-dumper]] · [[cs2-internal-sdk]] · [[present-hook]] · [[ntminhook]] · [[counterstrike2]]