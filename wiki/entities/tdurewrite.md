---
title: TDURewrite
kind: entity
topics: [reverse-engineering, graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/GaetanVigner__TDURewrite.md
  - wiki/sources/README-categories.md
updated: 2026-12-17
confidence: medium
---

# TDURewrite

**TDURewrite** (GaetanVigner/TDURewrite) is a native PC recompilation of the Xbox 360 game *Test Drive Unlimited*, translating its PowerPC executable statically into native C++ code to execute directly on host PC processors without a full-system emulator. (source: wiki/sources/descriptions/GaetanVigner__TDURewrite.md)

## Static Recompilation

The project leverages the **ReXGlue** SDK to perform ahead-of-time (AOT) recompilation, translating the Xbox 360's PowerPC guest machine instructions into native code. This allows the game to run at full performance directly on modern PC architecture without JIT overhead or emulation. (source: wiki/sources/descriptions/GaetanVigner__TDURewrite.md)

## Integration with Any360

TDURewrite integrates tightly with **[[entities/any360 | Any360]]**, a runtime framework that acts as the compatibility layer for Xbox 360 recompilation projects. It features:
- A high-performance **Vulkan** renderer.
- Native implementations of console system calls.
- Host-native versions of Xbox Developer Kit (XDK) library functions.

This static recompilation technique serves as an advanced demonstration of video game reverse engineering, digital preservation, and high-performance cross-platform porting. (source: wiki/sources/descriptions/GaetanVigner__TDURewrite.md)

## Positioning

Sits in the README **Xbox** static-recomp cluster beside other ReXGlue-based recompilation projects like [[ng2recomp]], [[wwe12-pc]], [[wwe-svr2009-recomp]], [[nhl-legacy-remaster]], and [[futari-recomp]]. This contrasts with full JIT-based emulation via [[xenia]]. (source: wiki/sources/README-categories.md)

## Links

- Repo: https://github.com/GaetanVigner/TDURewrite

## Related

[[entities/any360 | Any360]] · [[ng2recomp]] · [[wwe12-pc]] · [[wwe-svr2009-recomp]] · [[nhl-legacy-remaster]] · [[futari-recomp]] · [[xenia]] · [[concepts/xbox]] · [[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[overviews/graphics-api]]
