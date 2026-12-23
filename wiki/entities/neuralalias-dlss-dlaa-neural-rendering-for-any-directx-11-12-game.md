---
title: NeuralAlias
kind: entity
topics: [graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/cfitz3219__NeuralAlias-DLSS-DLAA-Neural-Rendering-for-any-DirectX-11-12-game.md
updated: 2026-12-23
confidence: high
---

# NeuralAlias

NeuralAlias is a runtime injection and wrapper tool designed to integrate next-generation graphics features into legacy DirectX 11 or 12 games that lack native support. (source: wiki/sources/descriptions/cfitz3219__NeuralAlias-DLSS-DLAA-Neural-Rendering-for-any-DirectX-11-12-game.md)

## Core Features

- **Upscaling & Frame Generation:** Integrates NVIDIA DLSS, DLAA, AMD FSR 3.1, and frame generation into legacy games.
- **Rendering Pipeline Hooking:** Uses C++ hooking libraries like **Detours** and **MinHook** to intercept the graphics rendering pipeline, allowing it to capture depth buffers and motion vectors to apply upscaling prior to HUD rendering.
- **Scene Analysis (Referee):** Features an intelligent heuristic system known as the "Referee" to dynamically analyze scene composition.
- **Interactive UI:** Provides a custom-sharpened, frosted-glass in-game overlay menu for live pipeline tuning.
- **Anti-Cheat Warning:** Designed for modders, graphics engineers, and reverse engineering enthusiasts, with caution advised against online use in anti-cheat-protected environments due to its active runtime interception.

## Implementation Details

The suite acts as a runtime proxy/wrapper injecting itself into DirectX 11/12 execution. By capturing the motion vectors and depth buffers from the game's internal render passes before HUD compositing, it inserts post-processing and upscaling steps directly into the pipeline.

## Related

- [[overviews/graphics-api]]
- [[concepts/present-hook]]
