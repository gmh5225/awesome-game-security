---
title: dx8wasm
kind: entity
topics: [graphics-api, game-engine]
sources:
  - wiki/sources/descriptions/fadi-labib__dx8wasm.md
updated: 2026-12-13
confidence: high
---

# dx8wasm

**dx8wasm** (fadi-labib/dx8wasm) is a reusable translation SDK written in C++ that enables classic DirectX 8-era Windows games using the fixed-function pipeline to be ported directly to the browser via WebAssembly (WASM) and WebGL2. It bridges the Direct3D 8 COM API with the modern web platform by generating fixed-function pipeline emulation dynamically as GLSL shaders, enabling game preservation and reverse-engineering efforts to target web environments at high performance. (source: wiki/sources/descriptions/fadi-labib__dx8wasm.md)

## Core Features

- **Direct3D 8 COM Translation:** Implements a direct representation of the Direct3D 8 COM interfaces, converting pipeline draw calls and state changes to WebGL2 context actions.
- **Fixed-Function Shader Generation:** Replaces DirectX 8's fixed-function pipeline with dynamically generated GLSL shaders that emulate the legacy transform, lighting, and texture stage blending states.
- **Win32-to-POSIX / Emscripten Shims:** Provides crucial operating system abstraction shims that translate essential Win32 API functions to Emscripten/POSIX environments.
- **SDL3 Platform Seam:** Uses modern **SDL3** for platform-agnostic windowing, audio, and event loop handling on the web.
- **Assets & Delivery Optimizations:**
  - **Streaming Browser Loader:** Enables progressive loading of assets as they are requested in the browser.
  - **Segmented Brotli Asset Packer:** Provides an offline asset pack tool utilizing segmented Brotli compression to optimize game payload sizes for the web.
  - **Origin Private File System (OPFS) Bridge:** Offers an opt-in browser storage mechanism using OPFS to store game assets and persistent states efficiently.
- **Telemetry & Validation:** Robust build telemetry tracks, logs, and alerts on any unimplemented Direct3D 8 or Win32 API features during runtime execution.

## Preservation and Research

dx8wasm acts as a foundational target for static recompilation, decompilation, and source-level porting of late 1990s and early 2000s commercial game titles. By eliminating dependency on full operating system emulation or virtualized CPU wrappers, it serves as a high-fidelity rendering and platform adapter. This positions it adjacent to browser-based emulation projects like [[bottleship]] and Win32 translation layers like [[emupc]].

## Links

- Repo: https://github.com/fadi-labib/dx8wasm

[[overviews/graphics-api]] · [[concepts/compatibility-layer]]
