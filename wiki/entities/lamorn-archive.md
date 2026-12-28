---
title: Lamorn Archive
kind: entity
topics: [reverse-engineering, game-engine, graphics-api]
sources:
  - wiki/sources/descriptions/Furion-93__lamorn-archive.md
updated: 2026-12-28
confidence: medium
---

# lamorn-archive

**Lamorn** ([Furion-93/lamorn-archive](https://github.com/Furion-93/lamorn-archive)) is a reverse-engineering workspace that reconstructs Nintendo Switch *Metroid Prime 4: Beyond* in C++ and supports a hybrid native PC build of the Switch 1 title. The published README line requires a user-supplied dump and ships no game data. (source: wiki/sources/descriptions/Furion-93__lamorn-archive.md)

## Matching-oriented decompilation

Recovered engine code is organized by subsystem across animation, audio, AI, physics, rendering, UI, world, and resource logic. Source files are address-tagged, shared headers group recovered interfaces, and Ghidra scripts export decompilation and function names for matching work. Python tools generate x86 IR and source, produce NEON and NVN helpers, and compare shaders against a Ryujinx-derived decoder. (source: wiki/sources/descriptions/Furion-93__lamorn-archive.md)

## Hybrid native PC port

A companion port layer implements Switch `nn` and NVN compatibility, Maxwell shader translation, Vulkan, and host I/O. A Windows/Linux launcher adds resolution options, mods, a randomizer, boss rush, and encounter configuration. CMake, MinGW, and English and German documentation cover setup, compilation, hybrid builds, and equivalence checks. (source: wiki/sources/descriptions/Furion-93__lamorn-archive.md)

## Audience

The project is aimed at reverse engineers and game-preservation researchers studying console binary recovery, hybrid decompilation, and native rehosting of commercial Switch software. Apply [[static-runtime-evidence]] the same way as other Switch native ports: keep recovered guest engine code distinct from reimplemented Horizon, NVN, and host I/O services. Beside the Metroid Dread static-recomp lane ([[metroid-dread-recomp]]), Lamorn is a decompilation-plus-port workspace rather than a whole-program AArch64 lift. (source: wiki/sources/descriptions/Furion-93__lamorn-archive.md)

## Links

- Repo: https://github.com/Furion-93/lamorn-archive

## Related

[[metroid-dread-recomp]] · [[khdays-port]] · [[halo2-decompiled]] · [[static-runtime-evidence]] · [[overviews/reverse-engineering]] · [[overviews/game-engine]] · [[overviews/graphics-api]]
