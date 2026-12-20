---
title: StrayiOS
kind: entity
topics: [reverse-engineering, mobile-security, graphics-api]
sources:
  - wiki/sources/descriptions/ibuhs__StrayiOS.md
  - wiki/sources/README-categories.md
updated: 2026-12-20
confidence: medium
---

# strayios

**ibuhs/StrayiOS** is a native porting wrapper and compatibility layer designed to run the Nintendo Switch version of *Stray* natively on iOS devices. The project enables direct **ARM64 execution** without any CPU emulation, delivering high performance on Apple mobile hardware. (source: wiki/sources/descriptions/ibuhs__StrayiOS.md)

## Architecture

- **Engine Translation:** The compatibility layer leverages the **NX 18** engine to map Switch NVN graphics calls to **Metal 4** APIs, with shaders pre-compiled on macOS to eliminate runtime compilation stutter. It also reimplements console-specific system APIs on top of iOS. (source: wiki/sources/descriptions/ibuhs__StrayiOS.md)
- **Cheat Injection & Bypassing:** To circumvent aggressive iOS code signing and kernel-enforced page protections (which prevent runtime memory patching or dynamic code execution typically used in mod menus), the project integrates **13 built-in game cheats** and switches directly into the compiled game binary at build time. (source: wiki/sources/descriptions/ibuhs__StrayiOS.md)

## Positioning

This repository serves as an educational resource and proof of concept demonstrating game reverse engineering, console-to-mobile graphics API translation, system emulation, and bypass mechanisms for OS-level modding restrictions. It is listed in the **Nintendo Switch** category alongside other native emulation and compatibility layers such as [[s2arm]]. (source: wiki/sources/descriptions/ibuhs__StrayiOS.md)

## Links

- Repo: https://github.com/ibuhs/StrayiOS

## Related

[[s2arm]] · [[switchrecomp-launcher]] · [[smg2-pc-recomp]] · [[overviews/emulation]] · [[overviews/mobile-security]] · [[overviews/graphics-api]]
