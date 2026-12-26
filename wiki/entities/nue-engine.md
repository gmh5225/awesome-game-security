---
title: NUE Engine
kind: entity
topics: [emulation, game-engine, reverse-engineering]
sources:
  - wiki/sources/descriptions/leonardo-ferioli__NUE-Engine.md
updated: 2026-12-26
confidence: high
---

# NUE Engine

NUE Engine is an open-source native C and C++ runtime designed for executing statically recompiled game console and PC binaries directly on modern platforms. It acts as a bridge between legacy hardware/architectures and modern systems by providing cross-platform hardware-specific compatibility layers for graphics, audio, memory, and input. (source: wiki/sources/descriptions/leonardo-ferioli__NUE-Engine.md)

## Tech Stack

- **Core Engine:** Written in C/C++ as a modern cross-platform native runtime.
- **Platform Seam:** Built on **SDL3** for platform-independent windowing, events, input, and audio handling.
- **Rendering Layer:** Leverages **bgfx** to support multiple modern graphics backends.
- **Upscaling & Frame Gen:** Integrates modern upscaling techniques including **AMD FSR** and **NVIDIA DLSS**.
- **Target OS:** Supports native execution across Windows, Linux, Android, and iOS.

## Preservation & Reverse Engineering

NUE Engine is primarily utilized for **game preservation, reverse engineering, and static recompilation**. By decoupling classic games from custom/proprietary emulator overheads and running them natively via high-level emulation (HLE) of hardware-specific compatibility layers, it allows vintage console binaries to run efficiently with modern enhancements. (source: wiki/sources/descriptions/leonardo-ferioli__NUE-Engine.md)

## Links

- Repo: https://github.com/leonardo-ferioli/NUE-Engine

## Related

[[concepts/static-runtime-evidence]] · [[concepts/compatibility-layer]] · [[overviews/emulation]] · [[overviews/game-engine]] · [[overviews/reverse-engineering]]
