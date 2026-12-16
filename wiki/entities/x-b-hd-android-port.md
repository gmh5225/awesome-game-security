---
title: X-B-HD Android Port
kind: entity
topics: [reverse-engineering, mobile-security, graphics-api]
sources:
  - wiki/sources/descriptions/idontwannabe520__X-B-HD-android-port.md
updated: 2026-12-16
confidence: medium
---

# x-b-hd-android-port

Unofficial static recompilation port of the PC (x86) version of *X-Blades HD* to **64-bit Android (ARM64)**. It disassembles original x86 machine code and lifts it into optimized C code before compilation for ARM64, serving as a comprehensive demonstration of game reverse engineering, binary translation, and multi-platform porting. (source: wiki/sources/descriptions/idontwannabe520__X-B-HD-android-port.md)

## Stack

- **Lifting & Optimization:** Custom Python tools disassemble the original x86 machine code and lift it to optimized C code, utilizing register cache (regcache) optimizations.
- **Runtime:** A custom C/C++ runtime replaces Windows subsystems to manage memory, threads, audio, and input on Android platforms.
- **Graphics Translation:** Direct3D 9 (D3D9) graphics are translated to Vulkan using a custom, patched version of **dxvk-native**.
- **GPU Drivers & Video:** Integrates **libadrenotools** to support custom GPU drivers on Snapdragon devices, alongside utilities for on-device video transcoding.

README category: Cheat / RE Tools (static recompilation pipeline).

## Audience

Researchers and developers studying binary translation, cross-architecture static recompilation (x86-to-ARM64), Direct3D-to-Vulkan translation on Android, and custom mobile GPU driver integration. (source: wiki/sources/descriptions/idontwannabe520__X-B-HD-android-port.md)

## Links

- Repo: https://github.com/idontwannabe520/X-B-HD-android-port

## Related

[[sc2-android-recomp]] · [[nfsu2recomp]] · [[static-runtime-evidence]] · [[overviews/reverse-engineering]] · [[overviews/mobile-security]] · [[overviews/graphics-api]]
