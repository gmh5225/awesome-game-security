---
title: UprisingRecompiled
kind: entity
topics: [reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/Angle-Brackets__UprisingRecompiled.md
updated: 2026-12-18
confidence: high
---

# UprisingRecompiled

**UprisingRecompiled** (Angle-Brackets/UprisingRecompiled) is a self-bootstrapping ahead-of-time (AOT) recompiler written in Rust that translates the Nintendo 3DS game *Kid Icarus: Uprising* to run natively on PC, Android, and Nintendo Switch. It features a custom ARM-to-x86/ARM64 compiler, native 16:9 widescreen and 21:9 ultrawide rendering, high-refresh-rate 3D frame interpolation, and local or online P2P multiplayer support. Additionally, the port integrates modern Keyboard and Mouse inputs, customizable dual-stick controls, motion-based gyro aiming, an interactive HUD designer, and an in-app mod and texture manager. It serves as an advanced reverse-engineering and preservation framework for running original console software with modern enhancements on contemporary hardware. (source: wiki/sources/descriptions/Angle-Brackets__UprisingRecompiled.md)

## Key Features

- **Self-Bootstrapping AOT Recompilation:** A custom-built ARM-to-x86/ARM64 compiler written in Rust that statically translates guest 3DS ARM machine code into optimized native instructions.
- **Modernized Graphics Rendering:** Native Vulkan API support with 16:9 widescreen and 21:9 ultrawide rendering alongside high-refresh-rate 3D frame interpolation.
- **Enhanced Controls & Input:** Integrates keyboard and mouse inputs, dual-stick controller customization, and motion-based gyro aiming.
- **Multiplayer & Networking:** Local or online P2P multiplayer support for multiplayer game preservation.
- **Modding Support:** Includes an interactive HUD designer and an in-app mod and texture manager for customization.

## Links

- Repo: https://github.com/Angle-Brackets/UprisingRecompiled

## Related

[[3beans]] · [[ctr-composer]] · [[overviews/emulation]] · [[overviews/reverse-engineering]]
