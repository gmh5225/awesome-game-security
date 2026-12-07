---
title: ReSettlered4
kind: entity
topics: [reverse-engineering, graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/fthomys__ReSettlered4.md
updated: 2026-12-07
confidence: medium
---

# ReSettlered4

Static recompilation project that translates *Die Siedler IV Gold* (GOG) / *The Settlers IV Gold* from original Win32/x86 PE modules into portable C so the title runs natively without Wine or CPU emulation. (source: wiki/sources/descriptions/fthomys__ReSettlered4.md)

## Stack

- **Lifter:** Capstone-based translator driven by per-module JSON configs and SHA256 module-identity checks; emits generated C linked with a hand-written runtime.
- **Runtime:** reimplements Win32, Direct3D 7, DirectSound, and related DLL behavior on SDL3 and SDL_GPU.
- **Build:** Make and GCC; measured hot-path compilation via bundled GCC or TinyCC; switchable binary patches.
- **Tooling:** PE scanners and profilers for analyzing shipped executables alongside the lift pipeline. (source: wiki/sources/descriptions/fthomys__ReSettlered4.md)

Users supply their own GOG game files (BYO). README category: static recompilation of a classic RTS with a documented reverse-engineering pipeline.

## Audience

Reverse engineers, preservationists, and game-security researchers who need evidence-driven study of legacy MSVC and DirectX-era binaries and a working native port reference—not live multiplayer anti-cheat work. (source: wiki/sources/descriptions/fthomys__ReSettlered4.md)

## Links

- Repo: https://github.com/fthomys/ReSettlered4

## Related

[[nfsu2recomp]] · [[mha2-remastered]] · [[openvoodoo]] · [[static-runtime-evidence]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]