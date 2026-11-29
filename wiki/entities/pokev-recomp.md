---
title: PokeV Recomp
kind: entity
topics: [game-hacking, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/didslima__PokeV-Recomp.md
updated: 2026-11-29
confidence: medium
---

# pokev-recomp

Work-in-progress native **Windows and Linux** port of *Pokémon Scarlet* and *Pokémon Violet* (Switch build **4.0.0**) via **static recompilation** of retail ARM64 machine code—not a conventional Switch emulator. Study material for Switch NSO layout, AArch64→x86-64 binary translation, Horizon high-level emulation (HLE), and NVN/Maxwell graphics lowering. (source: wiki/sources/descriptions/didslima__PokeV-Recomp.md)

## Stack

- **Lift:** Python tooling (**gen.py** and related analyzers) lifts guest ARM64 ahead of time into **C**, then compiles for **x86-64**.
- **Runtime:** C/C++ reimplementation of Switch OS services, filesystem, and audio.
- **Graphics:** **NVN→Vulkan**, including **Maxwell** shader translation.
- **Distribution:** Cross-platform builds; launcher supports saves, mods, and **PKHeX**-oriented cheat workflows.
- **Import:** C# utilities for bringing in encrypted **NSP** dumps.

## Audience

Reverse engineers and game-security researchers comparing Switch static-recomp and HLE boundaries beside other Pokémon and Horizon ports such as [[letsgo-recomp]] and [[new-pokemon-snap-recomp]]. Repository ships no retail assets; users must supply their own dump.

## Links

- Repo: https://github.com/didslima/pokev-recomp

## Related

[[letsgo-recomp]] · [[new-pokemon-snap-recomp]] · [[yw4recomp]] · [[totk-pc-recomp]] · [[tms-recomp]] · [[static-runtime-evidence]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]