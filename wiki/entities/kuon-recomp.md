---
title: Kuon Recomp
kind: entity
topics: [reverse-engineering, game-hacking, emulation]
sources:
  - wiki/sources/descriptions/TheBozos__Kuon_Recomp.md
updated: 2026-12-30
confidence: medium
---

# Kuon Recomp

**Kuon_Recomp** ([TheBozos](https://github.com/TheBozos/Kuon_Recomp)) is a **native Windows and Linux port** of the PlayStation 2 game *Kuon*. It **statically recompiles** the game's original code into C++ on the **BozoEngine** toolchain. The repository ships no game assets; users supply their own disc image of the North American release (SLUS-21007). (source: wiki/sources/descriptions/TheBozos__Kuon_Recomp.md)

## Architecture

| Component | Implementation |
|-----------|----------------|
| Main executable | Translated to C++ by BozoEngine |
| Library and kernel calls | Handled with native code by BozoEngine |
| Sound modules and vector unit microprograms | Translated with help from Python tools |
| Runtime | C++20, built with CMake |
| Display | SDL3 and OpenGL |
| Movie decoding | FFmpeg |

(source: wiki/sources/descriptions/TheBozos__Kuon_Recomp.md)

The resulting binary combines recompiled game logic with native replacements for library and kernel calls, the same split used by other [[compatibility-layer|compatibility layers]]. When studying a behavior, check which side produced it before attributing it to the retail game; see [[static-runtime-evidence]].

## Launcher and port features

- Bundled launcher that verifies the user's disc image and builds the game locally
- Widescreen and ultrawide support
- Adjustable resolution and frame rate
- Anti-aliasing
- Optional cheats

(source: wiki/sources/descriptions/TheBozos__Kuon_Recomp.md)

## Research use

The port is aimed at players, but its symbol maps, archive extraction tools, scripted testing bots, and detailed technical notes also support game reverse engineering and preservation research. (source: wiki/sources/descriptions/TheBozos__Kuon_Recomp.md) The launcher targets SLUS-21007, so re-verify symbol addresses before applying them to another release.

## Positioning

Kuon Recomp is a sibling of the same author's other BozoEngine ports, [[thebozos-breath-of-fire-dragon-quarter-recomp]] and [[the-lord-of-the-rings-the-return-of-the-king-recomp]]. [[vp2s-recomp]], also by TheBozos, uses the PS2Recomp toolchain. [[gow-pc-port]], [[mksm]], and [[ps2-port-engine]] cover other approaches to native PS2 ports, and [[ps2-ida-vu-micro]] helps locate and disassemble PS2 vector unit microcode.

## Related

[[overviews/emulation]] · [[overviews/reverse-engineering]] · [[compatibility-layer]] · [[static-runtime-evidence]] · [[thebozos-breath-of-fire-dragon-quarter-recomp]] · [[the-lord-of-the-rings-the-return-of-the-king-recomp]] · [[vp2s-recomp]] · [[gow-pc-port]] · [[ps2-port-engine]] · [[mksm]] · [[ps2-ida-vu-micro]]

## Links

- Repo: https://github.com/TheBozos/Kuon_Recomp
