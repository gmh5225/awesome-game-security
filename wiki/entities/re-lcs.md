---
title: reLCS
kind: entity
topics: [game-engine, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/Polarrrris__reLCS.md
updated: 2026-12-02
confidence: medium
---

# reLCS

**reLCS** ([Polarrrris/reLCS](https://github.com/Polarrrris/reLCS)) is a reverse-engineered source port of **Grand Theft Auto: Liberty City Stories** for studying and extending classic **RenderWare-era** GTA internals on modern and unconventional targets. (source: wiki/sources/descriptions/Polarrrris__reLCS.md)

## Targets and build

The tree targets **Linux**, **ARM handhelds**, **PlayStation 3 homebrew**, and traditional **PC** builds. Sources are mainly **C/C++** with **CMake** on Linux and **Premake** on Windows and PS3. PS3-specific code is gated behind compile-time defines so desktop builds stay clean. (source: wiki/sources/descriptions/Polarrrris__reLCS.md)

## Platform stack

Input and windowing go through **SDL2**. The port sits on the **reStories** and **reLCS-PS3** lineage within the wider **re3** modding ecosystem. Rendering uses **librw** with **Vulkan** and **OpenGL** or **OpenGL ES** backends. (source: wiki/sources/descriptions/Polarrrris__reLCS.md)

## Assets and audience

Operators supply **legally converted PS2 game assets** (BYO assets). The project is for reverse engineers, modders, and preservation researchers—not online anti-cheat or security tooling. (source: wiki/sources/descriptions/Polarrrris__reLCS.md)

## Related

[[game-gta-re3]] · [[grand-theft-auto-modding-source]] · [[regta]] · [[gta-reversed-modern]] · [[overviews/game-engine]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]] · [[research-rigor]]

## Links

- Repo: https://github.com/Polarrrris/reLCS