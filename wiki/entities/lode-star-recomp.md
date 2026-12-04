---
title: LodeStar Recomp
kind: entity
topics: [game-hacking, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/marcelkimo778-afk__LodeStar-Recomp.md
  - wiki/sources/README-categories.md
updated: 2026-12-04
confidence: medium
---

# lode-star-recomp

**LodeStar** ([marcelkimo778-afk/LodeStar-Recomp](https://github.com/marcelkimo778-afk/LodeStar-Recomp)) is a static recompiler and launcher that turns a user-supplied Nintendo Switch dump of *Pokémon Legends: Arceus* (**1.0.0**) into a native **Windows** executable built on the local machine. The repository ships **no game data or keys**; users provide their own dumps. (source: wiki/sources/descriptions/marcelkimo778-afk__LodeStar-Recomp.md)

## Lift pipeline

A **Python toolchain** lifts **ARM64** code from **ExeFS** and **NSO** modules into **C**. Builds rely on **LLVM** or **clang** with **profile-guided optimization**. A **.NET-based launcher** validates dumps, runs the one-time compile, and supports mods, input rebinding, and in-game overlays. (source: wiki/sources/descriptions/marcelkimo778-afk__LodeStar-Recomp.md)

## Runtime host

A **C/C++ runtime** emulates Switch kernel services, memory, threads, **IPC**, saves, and audio. Graphics maps the game’s **NVN** API to **Vulkan** with **Ryujinx-derived** shader translation. (source: wiki/sources/descriptions/marcelkimo778-afk__LodeStar-Recomp.md)

## Research use

Targets researchers and enthusiasts studying **Switch binary formats**, **static recompilation pipelines**, and **console-to-host graphics bridging** from legal dumps. Apply [[static-runtime-evidence]] discipline as for [[letsgo-recomp]] and [[totk-pc-recomp]]: separate lifted guest modules from reimplemented Horizon/NVN host services before citing renderer or gameplay fidelity. (source: wiki/sources/descriptions/marcelkimo778-afk__LodeStar-Recomp.md)

## Links

- Repo: https://github.com/marcelkimo778-afk/LodeStar-Recomp

## Related

[[letsgo-recomp]] · [[new-pokemon-snap-recomp]] · [[totk-pc-recomp]] · [[smo-recomp]] · [[static-runtime-evidence]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]