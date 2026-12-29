---
title: gow3-apple-native
kind: entity
topics: [emulation, reverse-engineering, graphics-api, mobile-security]
sources:
  - wiki/sources/descriptions/devinhurry__gow3-apple-native.md
updated: 2026-12-29
confidence: medium
---

# gow3-apple-native

**gow3-apple-native** (devinhurry/gow3-apple-native) is an experimental port of *God of War III Remastered* (PS4) to Apple Silicon Macs, iPhone, and iPad. The game code is compiled ahead of time to ARM64, and the console's graphics and system services are replaced by a host runtime. Users supply their own game dump. (source: wiki/sources/descriptions/devinhurry__gow3-apple-native.md)

## Components

| Part | What the source describes |
|------|---------------------------|
| Game code | Static ARM64 recompilation for macOS and iOS |
| Vulkan renderer | Includes code vendored from the shadPS4 emulator: PM4 command processing, GCN shader recompilation to SPIR-V, and texture detiling; the README entry lists it as Vulkan/MoltenVK |
| Metal renderer | Separate path for iOS with prebuilt shaders and pipeline state caches; the README entry names Metal 4 |
| Image and speed | MetalFX upscaling, frame generation, texture replacement, performance overlays |
| Input | Touch and controller |
| Extras | Built-in cheat options and a community shader catalogue |
| Tooling | Python build and verification scripts; Swift macOS launcher |

The code is mainly C, C++, Objective-C, and Metal. (source: wiki/sources/descriptions/devinhurry__gow3-apple-native.md)

## Reading its results

- **Two kinds of code run together.** Recompiled game code comes from the retail binary, while graphics and system services are replacements. Attribute a behavior to one side before citing it as original PS4 behavior (see [[static-runtime-evidence]]).
- **Two renderers.** A visual or timing result from the Metal path does not carry over to the Vulkan path, so record which one was used.
- **Unknowns.** The source gives no compatibility, completion, or performance figures, and does not say what the verification tooling checks. The README entry calls the project experimental.

## Compared with nearby projects

- [[iss-pc]] also builds on shadPS4 code for PS4 games, but keeps the original x86-64 binaries and runs them on an x86-64 PC. An ARM64 target needs the game code translated as well.
- [[strayios]] is another console-to-iOS port with built-in cheats, but the original Switch game is already ARM64 code, so it needs no CPU translation.
- [[gow-pc-port]] covers the first *God of War* on PS2, a different game, CPU, and toolchain.
- [[k3xpc]] applies static recompilation to a PS3 game on Windows.

## Relevance

Useful for studying console game recompilation, PS4 GPU translation, and native porting to Apple hardware. The source describes no online play or anti-cheat function. (source: wiki/sources/descriptions/devinhurry__gow3-apple-native.md)

## Links

- Repo: https://github.com/devinhurry/gow3-apple-native

## Related

[[iss-pc]] · [[strayios]] · [[gow-pc-port]] · [[k3xpc]] · [[x64-mac-recomp]] · [[ghidra-orbis]] · [[static-runtime-evidence]] · [[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
