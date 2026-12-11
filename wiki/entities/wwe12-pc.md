---
title: WWE '12 PC
kind: entity
topics: [reverse-engineering, graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/iMrBurn__wwe12-pc.md
  - wiki/sources/README-categories.md
updated: 2026-12-11
confidence: medium
---

# WWE '12 PC

**WWE '12 PC** (iMrBurn/wwe12-pc) is an unofficial native port of the Xbox 360 game *WWE '12* for Windows and Android systems, developed using static recompilation via the ReXGlue SDK instead of running inside a full-system emulator. (source: wiki/sources/descriptions/iMrBurn__wwe12-pc.md)

## Static recompilation

Uses the **ReXGlue** SDK to perform static binary translation, lifting PowerPC guest machine code into native PC and Android hosts. To translate console graphics command packets, the project features native **Vulkan**, **DirectX 11**, and **DirectX 12** renderers. The codebase serves as an advanced demonstration of static binary translation, GPU instruction decoding, and video game preservation. (source: wiki/sources/descriptions/iMrBurn__wwe12-pc.md)

## Features and Launcher

The project includes a companion launcher that provides save file management, custom game settings, and a built-in **Mod Maker** tool used to import superstars and moves from other games. Users must bring their own (BYO) legally obtained game assets to run the recompilation; no copyrighted game binaries or assets are shipped in the repository. (source: wiki/sources/descriptions/iMrBurn__wwe12-pc.md)

## Positioning

Sits in the README **Xbox** static-recomp cluster beside ReXGlue ports such as [[wwe-svr2009-recomp]] (which tackles the previous year's entry), [[nhl-legacy-remaster]], and [[futari-recomp]], as well as XenonRecomp titles like [[mcla-pc]] and [[dead-rising-2-case-zero-xenon-recomp]], contrasting with JIT-based emulation via [[xenia]]. Pair shader dump or translation study with [[static-runtime-evidence]]. (source: wiki/sources/README-categories.md)

## Links

- Repo: https://github.com/imrburn/wwe12-pc

## Related

[[wwe-svr2009-recomp]] · [[nhl-legacy-remaster]] · [[futari-recomp]] · [[mcla-pc]] · [[dead-rising-2-case-zero-xenon-recomp]] · [[xenia]] · [[static-runtime-evidence]] · [[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[overviews/graphics-api]]
