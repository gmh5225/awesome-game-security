---
title: gta-sa-unreal
kind: entity
topics: [reverse-engineering, game-engine, game-hacking]
sources:
  - wiki/sources/descriptions/sonochiwa__gta-sa-unreal.md
updated: 2026-12-06
confidence: medium
---

# gta-sa-unreal

**gta-sa-unreal** ([sonochiwa/gta-sa-unreal](https://github.com/sonochiwa/gta-sa-unreal)) is a standalone **64-bit reimplementation** of Grand Theft Auto: San Andreas PC **1.0 US** that preserves stock gameplay behavior while replacing the original **RenderWare** client with a modern **Unreal Engine 5.8** host. Gameplay logic lives in a portable **CMake-only C++ core**; the UE layer handles rendering, input, and platform integration from **user-converted, user-owned assets** (no retail assets shipped). (source: wiki/sources/descriptions/sonochiwa__gta-sa-unreal.md)

## Reverse-engineering and verification

Development is driven by RE of `gta_sa.exe`: byte-matching decompilation references, community reversed sources, **Ghidra** tooling, **Capstone** disassembly, and **Unicorn** oracle tests that compare the port **bit-for-bit** against original binary functions. A large **Python** toolchain supports asset conversion, editor automation, and regression scenarios. (source: wiki/sources/descriptions/sonochiwa__gta-sa-unreal.md)

## Audience

Reverse engineers, modders, and game security researchers who need a **readable, testable codebase** for classic GTA internals—not a simple plugin or trainer.

## Related

[[gta-reversed-modern]] · [[game-gta-re3]] · [[unreal-engine]] · [[static-runtime-evidence]] · [[research-rigor]] · [[overviews/reverse-engineering]] · [[overviews/game-engine]]

## Links

- Repo: https://github.com/sonochiwa/gta-sa-unreal (README: bit-exact UE5.8 port with Unicorn-oracle verification against original `gta_sa.exe` functions)