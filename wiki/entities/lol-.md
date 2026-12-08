---
title: lol- (Minimal Overlay)
kind: entity
topics: [game-hacking, game-engine, graphics-api, reverse-engineering]
sources:
  - wiki/sources/descriptions/infurik__LOL-.md
updated: 2026-12-08
confidence: medium
---

# lol- (Minimal Overlay)

**Minimal Overlay** (infurik; cheat / game:csgo) is a stripped-down **Linux** CS:GO client module focused on an on-screen overlay with **ESP** and **spectator tracking** rather than a full cheat suite. C++20 builds with **CMake** into a shared library loaded at runtime via a small toolbox script. The codebase hooks **SDL**, **Paint**, and **FrameStageNotify**, uses **VMT-style detours** and **pattern scanning** against Source engine client interfaces, and drives configuration through an **ImGui** menu backed by **OpenGL** and **SDL2**. Useful as a compact reference for Source engine **netvars**, rendering hooks, and overlay techniques on Linux without rage or aim features. (source: wiki/sources/descriptions/infurik__LOL-.md)

Complements minimal Linux interface scaffolds such as [[ghinterfacescsgo]] and fuller SDKs such as [[csgo-linux-cheat-sdk]], and sits beside feature-rich Linux internals like [[aimtux]] and [[anubis]] for overlay-only / educational hook study.

## Architecture highlights

| Component | Role |
|-----------|------|
| SDL / Paint / FrameStageNotify hooks | On-frame overlay draw and game-state staging on the Linux Source client |
| VMT detours + pattern scan | Resolve Source 1 client interfaces without a bundled gameplay feature set |
| ImGui + OpenGL + SDL2 | Runtime menu and overlay configuration |
| CMake `.so` + toolbox loader | Build and inject the module into the live CS:GO Linux process |

## Links

- Repo: https://github.com/infurik/lol-

## Related

[[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]] · [[ghinterfacescsgo]] · [[csgo-linux-cheat-sdk]] · [[solace-csgo]] · [[source-netvars]] · [[imgui]] · [[vac3-inhibitor]]