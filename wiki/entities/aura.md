---
title: Aura
kind: entity
topics: [reverse-engineering, game-engine]
sources:
  - wiki/sources/descriptions/denoflionsx__Aura.md
updated: 2026-12-21
confidence: high
---

# Aura

**Aura** (denoflionsx/Aura) is an unofficial cross-platform **source port** and **preservation framework** for the four classic PlayStation 2 games in the *.hack* IMOQ series (*Infection*, *Mutation*, *Outbreak*, and *Quarantine*). Written in **C++20**, the project is built upon the separate, clean-room decompilation of the games' four-volume Super-ROM, known as `IMOQ_Decomp`. It targets Windows, Linux, Android, and the web, using CMake, Clang, and Vulkan for rendering, and incorporates a Lua API that enables custom user interface mods and player models. (source: wiki/sources/descriptions/denoflionsx__Aura.md)

Aura represents a modern, cross-platform preservation and modding framework for retro gaming enthusiasts, showcasing how static decompilation and modern C++ can be combined to resurrect and extend legacy console software without relying on heavy emulators.

## Architecture and Key Features

| Area | Approach |
|------|----------|
| **Foundation** | Built upon the clean-room `IMOQ_Decomp` decompilation project of the original PS2 four-volume Super-ROM. |
| **Language & Toolchain** | Written in C++20; builds with CMake and Clang. |
| **Graphics API** | Utilizes Vulkan for rendering, ensuring cross-platform capability and high performance on modern hardware. |
| **Modding Support** | Incorporates a comprehensive Lua API to facilitate custom user interface modifications and user-provided player models. |
| **Platform Support** | Targets Windows, Linux, Android, and web environments from a single unified codebase. |

## Preservation & Decompilation Context

Unlike full system emulators which interpret Emotion Engine (R5900) machine code at runtime, Aura relies on ahead-of-time (AOT) static analysis and clean-room decompilation of the original PS2 ROM. This allows the codebase to run natively on the host processor and GPU, resulting in higher execution efficiency, modern high-resolution rendering, and easier integration of scripting interfaces (such as Lua) for community-driven modding.

In the preservation and porting space, it aligns with other PS2 R5900-focused recreation efforts such as [[gow-pc-port]], [[vp2s-recomp]], [[mksm]], and verified decompilation ports like [[ps2-port-engine]].

## Links

- Repo: https://github.com/denoflionsx/Aura (.hack IMOQ PS2 series native source-port)

## Related

[[gow-pc-port]] · [[vp2s-recomp]] · [[mksm]] · [[ps2-port-engine]] · [[khdays-port]] · [[concepts/static-runtime-evidence]] · [[overviews/reverse-engineering]] · [[overviews/game-engine]]
