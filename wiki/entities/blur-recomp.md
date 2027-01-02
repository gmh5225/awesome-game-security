---
title: Blur Recomp
kind: entity
topics: [reverse-engineering, graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/buberlo__blur-recomp.md
updated: 2027-01-02
confidence: medium
---

# Blur Recomp

**Blur Recomp** (buberlo/blur-recomp) is an ahead-of-time static recompilation framework and native runtime that runs the 2010 Windows racing game *Blur* on Apple Silicon macOS, iOS, iPadOS, and Android. It uses neither x86 emulation nor JIT compilation. (source: wiki/sources/descriptions/buberlo__blur-recomp.md)

## Stack

| Component | Role |
|-----------|------|
| **Lifter** | Python-based; uses Capstone to disassemble the game's PE32 executable and the Visual C++ 2008 runtime, translating roughly 55,000 x86 functions into C++20 source compiled for ARM64 |
| **Runtime** | Mostly C++, with Objective-C++ and Java for platform integration; implements Win32 APIs, threading, a virtual filesystem, and a guarded 4 GiB guest address space |
| **Platform** | SDL3 and native shells handle audio, input, and windowing |
| **Graphics** | Direct3D 9 layer translating rendering commands and Shader Model 1.x–3.0 bytecode to Metal on Apple platforms and Vulkan 1.1 with SPIR-V on Android; shader caching and optional compact texture transcoding |

(source: wiki/sources/descriptions/buberlo__blur-recomp.md)

## Scope and limits

The project targets game preservation and porting by users who supply their own copy of *Blur*. It also serves as a reference for reverse engineers and developers studying binary lifting and graphics API translation. (source: wiki/sources/descriptions/buberlo__blur-recomp.md)

## Positioning

Listed under **Cheat → RE Tools**, Blur Recomp follows the same pattern as [[nfsu2recomp]]: a Python lifter, a hand-written Win32 runtime, and Direct3D 9 translated to Metal for a single 32-bit x86 racing game. Blur Recomp also targets iOS, iPadOS, and Android. [[homeport]] and [[x64-mac-recomp]] apply static recompilation more broadly on Apple Silicon, while [[emupc]] runs Windows games on iOS through JIT translation. See [[concepts/compatibility-layer]].

## Links

- Repo: https://github.com/buberlo/blur-recomp

## Related

[[concepts/compatibility-layer]] · [[nfsu2recomp]] · [[homeport]] · [[x64-mac-recomp]] · [[rbo-rebuilt]] · [[emupc]] · [[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
