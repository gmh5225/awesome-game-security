---
title: GHWoR Ultimate Edition
kind: entity
topics: [reverse-engineering, graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/ElGuslml__GHWoR-Ultimate-Edition.md
updated: 2026-12-23
confidence: medium
---

# GHWoR: Ultimate Edition

**GHWoR: Ultimate Edition** (ElGuslml/GHWoR-Ultimate-Edition) is a native PC port of the Xbox 360 rhythm video game *Guitar Hero: Warriors of Rock*, created via static recompilation of the original game executable using the **ReXGlue SDK**. (source: wiki/sources/descriptions/ElGuslml__GHWoR-Ultimate-Edition.md)

## Static Recompilation and Rendering

The project performs static binary translation on the guest PowerPC machine code to execute natively on modern PC hosts without running a full-system emulator. It integrates a custom **Vulkan-based native renderer** that supports:
*   High frame rates up to 240 FPS.
*   Widescreen displays and modern image upscaling technologies.
*   Achievements and local DLC loading. (source: wiki/sources/descriptions/ElGuslml__GHWoR-Ultimate-Edition.md)

## Advanced Feature Set

It allows importing songs and assets from other games in the franchise and Clone Hero. To build complete and realistic concert experiences, the project utilizes:
*   **AI-driven audio separation** to split imported music tracks.
*   **AI speech animation algorithms** to generate full, synchronized drummer, vocalist, and lighting performances.

This project serves as an advanced showcase of static executable recompilation, game reverse engineering, and community-driven game preservation. (source: wiki/sources/descriptions/ElGuslml__GHWoR-Ultimate-Edition.md)

## Positioning

Sits in the README **Xbox** static-recomp cluster beside ReXGlue ports such as [[wwe-svr2009-recomp]], [[wwe12-pc]], [[nhl-legacy-remaster]], and [[futari-recomp]], as well as XenonRecomp titles like [[mcla-pc]] and [[dead-rising-2-case-zero-xenon-recomp]], contrasting with JIT-based emulation via [[xenia]]. Pair shader dump or translation study with [[static-runtime-evidence]]. (source: wiki/sources/descriptions/ElGuslml__GHWoR-Ultimate-Edition.md)

## Links

*   Repo: https://github.com/ElGuslml/GHWoR-Ultimate-Edition

## Related

[[wwe-svr2009-recomp]] · [[wwe12-pc]] · [[nhl-legacy-remaster]] · [[futari-recomp]] · [[mcla-pc]] · [[dead-rising-2-case-zero-xenon-recomp]] · [[xenia]] · [[static-runtime-evidence]] · [[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[overviews/graphics-api]]
