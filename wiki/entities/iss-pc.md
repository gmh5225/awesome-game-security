---
title: iss_pc (inFAMOUS PC port)
kind: entity
topics: [game-hacking, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/HayatoG__iss_pc.md
updated: 2026-12-04
confidence: medium
---

# iss-pc

Native PC port of *inFAMOUS Second Son* and *inFAMOUS First Light* that runs legally dumped PS4 game binaries without interpreting guest CPU on a host VM. Study material for [[static-runtime-evidence]] separation between retail Orbis modules and a rehosted compatibility layer, GNM→Vulkan translation, and documented client-side cheat/mod hooks on a native x86-64 executable—not live online anti-cheat research. (source: wiki/sources/descriptions/HayatoG__iss_pc.md)

## Stack

- **Runtime:** C++ on a **shadPS4**-derived layer that reimplements PlayStation system services, translates **GNM** graphics to **Vulkan**, and patches or hooks original binaries where required.
- **Launcher:** Qt Quick UI for install, graphics presets, **DLSS**/**FSR**, benchmarks, saves, and mod or cheat **XML** loading via documented cheat-hook and memory-patching facilities.
- **Tooling:** Python build, performance trace, import analysis, and packaging helpers for **Windows** and **Linux**.
- **Distribution:** BYO dump; playable in active development.

## Audience

Players and researchers comparing console-to-PC porting stacks, low-level OS compatibility layers, GPU shader translation, and how client modifications are applied in a rehosted executable.

## Links

- Repo: https://github.com/HayatoG/iss_pc

## Related

[[slopstation]] · [[ghidra-orbis]] · [[ida-ps4-helper]] · [[gow-pc-port]] · [[static-runtime-evidence]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
