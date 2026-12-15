---
title: ViceCore
kind: entity
topics: [emulation, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/vicecore1__ViceCore.md
updated: 2026-12-15
confidence: high
---

# vicecore

**ViceCore** is an open-source compatibility layer, shader recompiler, and launcher designed to run Xbox Series X and S console titles natively on Windows x64 PCs running DirectX 12. Written primarily in Rust, it translates console PE32+ executables, custom DirectX 12 graphics commands, DirectStorage streams, and audio formats into native Windows subsystems. (source: wiki/sources/descriptions/vicecore1__ViceCore.md)

## Key Features

- **Shader Recompilation:** Features an RDNA2-to-DXIL shader recompiler to run console shaders on PC hardware.
- **Subsystem Translation:** Maps and translates Xbox Series X/S custom DirectX 12 graphics commands, DirectStorage streams, and audio formats into native Windows APIs and subsystems.
- **Upscaling & Frame Generation:** Integrated with modern PC gaming technologies, including DLSS and FSR.
- **Launcher & In-Game Hub:** Includes a custom launcher and an in-game hub specifically tailored for managing game mods.
- **Preservation & Modding:** Serves as a crucial vehicle for game preservation, console emulation, reverse engineering, and custom modding of Xbox Series console releases.

## Links

- Repo: https://github.com/vicecore1/ViceCore

## Related

[[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]] · [[concepts/xbox]]
