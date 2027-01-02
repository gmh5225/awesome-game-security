---
title: Project Little Angels
kind: entity
topics: [reverse-engineering, graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/startuga__project-little-angels.md
updated: 2027-01-02
confidence: medium
---

# Project Little Angels

**Project Little Angels** (startuga/project-little-angels) is an unofficial native Windows port of the Nintendo Switch version of *Bayonetta 2*, built with static recompilation and written in C++20. The README entry names Switch version 1.2.0 as its target. (source: wiki/sources/descriptions/startuga__project-little-angels.md)

## Stack

| Component | Role |
|-----------|------|
| **Recompiler** | Loads and analyzes the game's AArch64 executable, translates its instructions into C++, and compiles the result locally on the user's PC |
| **Runtime** | Custom high-level emulation of console system services |
| **Graphics** | Maps NVN commands to Vulkan 1.3 and translates Maxwell shaders to SPIR-V |

(source: wiki/sources/descriptions/startuga__project-little-angels.md)

## Optional enhancements

- **Display:** higher resolutions, ultrawide displays, unlocked frame rates, and HDR
- **Image quality:** DLSS, FSR, and XeSS upscaling, plus improved shadows
- **Gameplay:** an in-game cheat menu with chapter selection

(source: wiki/sources/descriptions/startuga__project-little-angels.md)

## Scope and audience

The project is aimed at players who want to run their own copy of the game on PC, and users must supply their own dump. It also serves as a reference for developers studying console binary analysis and static recompilation. (source: wiki/sources/descriptions/startuga__project-little-angels.md)

## Positioning

Listed under **Cheat → RE Tools**. It follows the same overall design as other Switch static recompilation ports in the wiki, pairing translated AArch64 code with a high-level emulation runtime and an NVN-to-Vulkan renderer. [[tms-recomp]] also lifts AArch64 to C++ and offers DLSS and FSR upscaling, [[smo-recomp]] likewise translates Maxwell shaders to SPIR-V, and [[xcx-recomp]] applies the approach to another Switch title. See [[concepts/compatibility-layer]].

## Links

- Repo: https://github.com/startuga/project-little-angels

## Related

[[concepts/compatibility-layer]] · [[tms-recomp]] · [[smo-recomp]] · [[xcx-recomp]] · [[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
