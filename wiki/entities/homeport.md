---
title: Homeport
kind: entity
topics: [reverse-engineering, graphics-api, emulation]
sources:
  - wiki/sources/descriptions/KwaminaWhyte__homeport.md
updated: 2026-12-28
confidence: medium
---

# Homeport

**homeport** ([KwaminaWhyte](https://github.com/KwaminaWhyte/homeport)) is a **static recompilation toolkit and Mac app** that turns **32-bit Windows game executables** into native Apple Silicon applications. It translates x86 machine code to C and compiles it, without Wine, an emulator, Rosetta, or a virtual machine. (source: wiki/sources/descriptions/KwaminaWhyte__homeport.md)

## Components

| Part | Role |
|------|------|
| Converter | Python on Capstone and pefile; handles integer, x87, MMX, and SSE to SSSE3 code, plus threads, exceptions, and DLLs shipped beside the program |
| Compatibility layer | Custom C/C++ replacement for windowing, GDI, DirectDraw, DirectSound, DirectInput, XInput, Winsock, files, and the registry |
| Direct3D 8–11 | Runs through DXVK and MoltenVK |
| Direct3D 12 | Early support on the project's own layer |
| Survey tool | Inspects an executable without running it and reports which features it needs and which are missing |
| Front end | SwiftUI app for the game library, saves, and per-game settings |

(source: wiki/sources/descriptions/KwaminaWhyte__homeport.md)

## Limits

- 64-bit games are not supported.
- Copy protection and anti-cheat are deliberately not bypassed.

(source: wiki/sources/descriptions/KwaminaWhyte__homeport.md)

## Research use

Useful for game preservation and porting, and as a reference for binary translation, PE analysis, and Windows API reimplementation. (source: wiki/sources/descriptions/KwaminaWhyte__homeport.md)

The survey report is a static inference about what a program needs, so confirm it against a run of the converted build. When behavior differs from the original, separate translated game code from the replacement Win32 layer and the DXVK/MoltenVK path before assigning a cause; see [[static-runtime-evidence]].

## Related

[[x64-mac-recomp]] · [[apple-silicon-port-factory]] · [[nfsu2recomp]] · [[bottleship]] · [[compatibility-layer]] · [[static-runtime-evidence]] · [[overviews/graphics-api]] · [[overviews/reverse-engineering]]

## Links

- Repo: https://github.com/KwaminaWhyte/homeport
