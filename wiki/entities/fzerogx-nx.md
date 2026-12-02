---
title: FZeroGX-nx
kind: entity
topics: [reverse-engineering, game-hacking, graphics-api]
sources:
  - wiki/sources/descriptions/Thaolia__FZeroGX-nx.md
  - wiki/sources/README-categories.md
updated: 2026-12-02
confidence: medium
---

# FZeroGX-nx

**FZeroGX-nx** ([Thaolia/FZeroGX-nx](https://github.com/Thaolia/FZeroGX-nx)) is a **native Nintendo Switch homebrew port** of *F-Zero GX* that builds and runs **decompiled GameCube game sources on AArch64** instead of wrapping a full GameCube emulator. Implementation is mainly **C** with **libnx** and **deko3d**, plus **Python** build and analysis tooling. (source: wiki/sources/descriptions/Thaolia__FZeroGX-nx.md)

## Platform layer

The project replaces the original **GameCube SDK** with a compatibility layer that emulates OS, DVD, video, **GX** graphics, audio, pads, and memory cards while **mapping GX command streams to deko3d shaders**. It links against a read-only **fzero-gx-decomp** submodule and loads data from the user’s own disc—**no retail game code or assets** ship in the repository. (source: wiki/sources/descriptions/Thaolia__FZeroGX-nx.md)

## Tooling

Developer-facing pieces include **LP64 probing**, per-file compile/link analysis, **ABI checks**, and optional **trace** and **heap-instrumented NRO** builds. (source: wiki/sources/descriptions/Thaolia__FZeroGX-nx.md)

## Audience

Aimed at **decompilation, preservation, and low-level porting** work where researchers need to study, compile, and run legacy commercial game logic on modern hardware **without a full emulator stack**—not live anti-cheat or online-service analysis. (source: wiki/sources/descriptions/Thaolia__FZeroGX-nx.md)

## Related

[[cod6-nx]] · [[sdnx]] · [[switchwakerhd]] · [[gamecube-webgpu]] · [[static-runtime-evidence]] · [[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[overviews/graphics-api]]

## Links

- Repo: https://github.com/Thaolia/FZeroGX-nx