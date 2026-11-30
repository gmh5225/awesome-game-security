---
title: gamecube-webgpu
kind: entity
topics: [graphics-api, reverse-engineering, game-hacking]
sources:
  - wiki/sources/README-categories.md
  - wiki/sources/descriptions/alishobeiri__gamecube-webgpu.md
updated: 2026-11-30
confidence: medium
---

# gamecube-webgpu

**gamecube-webgpu** ([alishobeiri/gamecube-webgpu](https://github.com/alishobeiri/gamecube-webgpu)) is a browser port of the **Dolphin** emulator that runs GameCube disc images and homebrew locally in a web tab **without uploading files to a server**. It uses **WebAssembly** for PowerPC CPU emulation—with a JIT compiling hot interpreter blocks—and a custom **WebGPU** backend with **WGSL** shaders for GameCube graphics, plus **Web Audio** and **AudioWorklets** for sound. The codebase is mainly C++ and JavaScript, built with **Emscripten** and **CMake**, and includes shared-memory command streaming and Dolphin core patches for the web platform. Bundled homebrew demos, in-browser save states, keyboard and gamepad input, and a local Python dev server with **cross-origin isolation** headers support development and testing. (source: wiki/sources/descriptions/alishobeiri__gamecube-webgpu.md)

Suited to emulation researchers, reverse engineers studying GameCube software behavior in a sandboxed host, and anyone experimenting with high-fidelity console emulation on modern browser GPU and WASM stacks—not commercial anti-cheat or live online security. Sits in the README **GameCube/Wii** lane (~3 with [[gecko]] and [[gc-wii-game-fixes]]) and beside browser emulation stacks such as [[bottleship]] and [[orthros]] for WebGPU/WASM graphics research.

## Stack highlights

- WASM PowerPC JIT + Dolphin interpreter hot-block compilation (source: wiki/sources/descriptions/alishobeiri__gamecube-webgpu.md)
- Custom WebGPU renderer with WGSL; shared-memory GPU command streaming (source: wiki/sources/descriptions/alishobeiri__gamecube-webgpu.md)

## Links

- Repo: https://github.com/alishobeiri/gamecube-webgpu

## Related

[[gc-wii-game-fixes]] · [[gecko]] · [[bottleship]] · [[orthros]] · [[overviews/graphics-api]] · [[overviews/reverse-engineering]] · [[overviews/game-hacking]]