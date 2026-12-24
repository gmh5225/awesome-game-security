---
title: WarriorsReborn
kind: entity
topics: [reverse-engineering, graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/mattiasribera__WarriorsReborn.md
updated: 2026-12-24
confidence: medium
---

# WarriorsReborn

**WarriorsReborn** (mattiasribera/WarriorsReborn) is a native Windows and Linux port and static recompilation project of the classic Xbox game *The Warriors* (2005), designed to run on modern PCs natively using the user's own legally obtained disc image. (source: wiki/sources/descriptions/mattiasribera__WarriorsReborn.md)

## High-Level Emulation and Modding

The project features a custom high-level emulation (HLE) runtime that translates game code to run natively on modern operating systems without the need for full-system emulation. It includes:
*   A high-level emulation runtime written in C and C++.
*   Performance enhancements such as widescreen support and 60 FPS gameplay.
*   A Lua-based modding framework, allowing users to modify or extend the game. (source: wiki/sources/descriptions/mattiasribera__WarriorsReborn.md)

## Advanced Rendering and Audio

To modernize the visual and auditory experience, the project incorporates advanced rendering and audio techniques:
*   **Vulkan Renderer**: Featuring modern lighting, widescreen support, 60 FPS gameplay, and companion launcher integration.
*   **Temporal Anti-Aliasing (TAA)** & **Ambient Occlusion**: Modernizing the retro visual aesthetic.
*   **Volumetric Fog**: Enhancing environment atmosphere.
*   **Steam Audio Integration**: Providing advanced modern acoustic simulation and spatial audio. (source: wiki/sources/descriptions/mattiasribera__WarriorsReborn.md)

This project serves as an educational and practical reference for reverse engineering, binary translation, and retro game preservation.

## Positioning

Sits in the README **Xbox** static-recomp cluster beside other original Xbox recompilation projects like [[jsrf-recomp]] (which statically compiles Jet Set Radio Future to macOS), [[college-football-2004]] (which re-hosts NCAA Football 2004 on Windows and Linux), and [[entities/vcop3-recomp | Virtua Cop 3 Recompiled]], as well as Xbox 360 static-recomp titles under ReXGlue (such as [[wwe12-pc]] and [[entities/ghwor-ultimate-edition | GHWoR: Ultimate Edition]]). Pair with [[static-runtime-evidence]]. (source: wiki/sources/descriptions/mattiasribera__WarriorsReborn.md)

## Links

*   Repo: https://github.com/mattiasribera/WarriorsReborn

## Related

[[jsrf-recomp]] · [[college-football-2004]] · [[entities/vcop3-recomp]] · [[entities/ghwor-ultimate-edition]] · [[wwe12-pc]] · [[xenia]] · [[static-runtime-evidence]] · [[overviews/reverse-engineering]] · [[overviews/emulation]] · [[overviews/graphics-api]]
