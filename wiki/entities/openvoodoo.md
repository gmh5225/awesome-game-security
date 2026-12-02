---
title: OpenVoodoo
kind: entity
topics: [graphics-api, reverse-engineering]
sources:
  - wiki/sources/descriptions/2kfi__openvoodoo.md
updated: 2026-12-02
confidence: medium
---

# OpenVoodoo

**OpenVoodoo** (2kfi/openvoodoo) is an independent, clean-room open-source compatibility layer that exposes legacy Windows graphics APIs through game-local proxy DLLs and library shims. C++17 with CMake builds for x86 and x64; stable C ABI; Rust wrapper crate; native Win32 configuration panel with INI settings.

COM vtable routing and arity-correct stubs cover DirectDraw, Direct3D 7 through 12 output shims, and Glide 2.x/3.x, plus a software reference rasterizer and an optional runtime-loaded Vulkan backend with software fallback. Tooling includes DXVK game-local installation scripts, export verification, and feature-matrix documentation for shim coverage. Targets developers and researchers who need to run, test, or analyze older PC games and applications that depend on deprecated graphics stacks without copying proprietary upstream wrappers. (source: wiki/sources/descriptions/2kfi__openvoodoo.md)

## Links

- Repo: https://github.com/2kfi/openvoodoo

## Related

[[dxwrapper]] · [[legacy-game-launcher]] · [[d2gi]] · [[free-direct]] · [[bottleship]] · [[ffnx]] · [[overviews/graphics-api]] · [[overviews/reverse-engineering]]