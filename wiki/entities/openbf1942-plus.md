---
title: OpenBF1942-Plus
kind: entity
topics: [game-engine, reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/OpenGamePlus__OpenBF1942-Plus.md
updated: 2026-11-29
confidence: medium
---

# OpenBF1942-Plus

**OpenBF1942-Plus** ([OpenGamePlus/OpenBF1942-Plus](https://github.com/OpenGamePlus/OpenBF1942-Plus)) is a clean-room **C++17** reimplementation of Electronic Arts' **Refractor 1** engine that loads *Battlefield 1942* content from a legally owned retail install on modern **Linux** and **Windows**. (source: wiki/sources/descriptions/OpenGamePlus__OpenBF1942-Plus.md)

## Stack

The runtime uses **CMake**, **SDL2**, **OpenGL 3.3**, and **Jolt Physics**. Companion **Python 3** (stdlib-only) tools parse and document proprietary archives, level scripts, meshes, animation, and related assets, backed by extensive format and architecture write-ups. Researchers can trace how retail data drives terrain, rules, **AI**, audio, and rendering. Recorded live sessions helped decode multiplayer transport, server query traffic, and most in-game network events and object updates. (source: wiki/sources/descriptions/OpenGamePlus__OpenBF1942-Plus.md)

## Scope

The project targets **interoperability research** and long-term **preservation**—it does not ship game data or copy original binaries. The roadmap points toward custom clients and servers that can interoperate with the legacy title. **BYO retail install** is required.

## Audience

Engine developers and reverse engineers studying proprietary EA Refractor-era formats, scripted level logic, AI behavior, and legacy multiplayer wire protocols—not live anti-cheat bypass or cheat delivery.

## Related

[[overviews/game-engine]] · [[overviews/reverse-engineering]] · [[fs15-reconstruction]] · [[bf1943-tool-suite]] · [[bfbc2-tool-suite]] · [[static-runtime-evidence]]

## Links

- Repo: https://github.com/OpenGamePlus/OpenBF1942-Plus