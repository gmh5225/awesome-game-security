---
title: XODK
kind: entity
topics: [emulation, game-engine, graphics-api]
sources:
  - wiki/sources/descriptions/kooscode__xodk.md
updated: 2026-12-28
confidence: medium
---

# XODK

XODK, the Xbox Open Development Kit (kooscode/xodk), is an open-source SDK for building homebrew titles for the original [[concepts/xbox|Xbox]]. It grew out of nxdk and is aimed at homebrew developers and people porting existing original Xbox projects who want an open alternative to Microsoft's XDK. (source: wiki/sources/descriptions/kooscode__xodk.md)

## Toolchain and runtime

- Written primarily in C++23 and built with LLVM 21 and GNU make.
- C17 and C++23 runtime based on picolibc and LLVM libc++.
- Development hosts: Windows, macOS, and Linux.
- Build outputs: XBE executables and disc images.

(source: wiki/sources/descriptions/kooscode__xodk.md)

## Libraries

| Area | Support |
|------|---------|
| Graphics | 3D on the NV2A GPU through OpenGL 1.5 and OpenGL ES 1.1 |
| Platform layer | SDL3 |
| Audio | Hardware audio with DSP effects |
| Input and media | Controller input and video playback |
| Interface | User interface toolkit |
| Networking | Online sign-in, matchmaking, friends, and leaderboards |

(source: wiki/sources/descriptions/kooscode__xodk.md)

## Deployment, debugging, and profiling

Developers can deploy, debug, and profile titles on the [[entities/xemu|xemu]] emulator or on console hardware. The tooling includes a command-line tool, a VS Code extension, and the XODK Dash dashboard. The README entry also notes a performance profiler and remote gdb debugging of homebrew and retail titles via the OXOS BIOS. (source: wiki/sources/descriptions/kooscode__xodk.md)

## Links

- Repo: https://github.com/kooscode/xodk (README category: Xbox)

## Related

[[concepts/xbox]] · [[entities/xemu]] · [[entities/xqemu]] · [[overviews/emulation]] · [[overviews/game-development]] · [[overviews/graphics-api]]
