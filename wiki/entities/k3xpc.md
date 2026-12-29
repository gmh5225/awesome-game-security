---
title: K3XPC
kind: entity
topics: [emulation, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/dodoflump__K3XPC.md
updated: 2026-12-29
confidence: medium
---

# K3XPC

**K3XPC** ([dodoflump/K3XPC](https://github.com/dodoflump/K3XPC)) is a native Windows port of PlayStation 3 *Killzone 3*. It statically recompiles the original PPU and SPU code from the user's own copy into x86-64 so the game runs without a console emulator. The runtime is mainly C++20 (CMake, clang-cl) and pairs custom PPU/SPU recompilers and shader-translation tools with a Vulkan renderer that implements RSX graphics and PlayStation 3 system services. (source: wiki/sources/descriptions/dodoflump__K3XPC.md)

## Runtime and host features

- **Static recompilation:** PPU and SPU guest code is translated ahead of time to x86-64 rather than executed under a full PS3 emulator.
- **Host services:** Multicore scheduling of SPU workloads, GPU post-processing, and ahead-of-time shader compilation.
- **Native PC features:** Resolutions up to 4K, HDR, keyboard and mouse plus Xbox and DualShock controllers, and split-screen campaign co-op.
- **Bring-your-own assets:** The repository holds port source, tests, and analysis tools and includes no game assets; playing requires a legally owned disc and update.

## Audience

Aimed at players who want the original engine on modern PCs and at reverse engineers studying PS3 static recompilation, Cell runtime high-level emulation, and console-to-native game ports. (source: wiki/sources/descriptions/dodoflump__K3XPC.md)

## Positioning

Sits in the PS3 PPU/SPU static-recomp cluster beside [[gt5-recomp]] (ps3recomp GT5 port with D3D12/Vulkan RSX) and [[motorstorm-mv-recomp]] (WIP MotorStorm translation). Pair with [[static-runtime-evidence]] when labeling which guest code is lifted versus which RSX and system services are implemented on the host.

## Links

- Repo: https://github.com/dodoflump/K3XPC [Killzone 3 (PS3) native Windows port via PPU/SPU static recompilation, Vulkan RSX runtime, and package/RSX analysis tools (BYO game copy, no game files)]

## Related

[[gt5-recomp]] · [[motorstorm-mv-recomp]] · [[spu2c]] · [[static-runtime-evidence]] · [[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
