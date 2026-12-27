---
title: ReDSF (ReDriver San Francisco)
kind: entity
topics: [game-engine, graphics-api, reverse-engineering]
sources:
  - wiki/sources/descriptions/Refilewski__ReDSF.md
updated: 2026-12-27
confidence: medium
---

# ReDSF (ReDriver San Francisco)

**ReDSF** (Refilewski/ReDSF) is a pair of independent fan projects for the PC version of *Driver: San Francisco* (2011, patch 1.04): a new engine that reads the files of the user's own game copy, and a graphics mod for the original 32-bit game. (source: wiki/sources/descriptions/Refilewski__ReDSF.md)

## Components

| Component | Stack | Scope |
|-----------|-------|-------|
| Engine | Rust, Vulkan 1.3, GLSL | Free driving across the whole city with all 150 cars, traffic, and damage; one look measured against the original renderer, one modern ray-traced look; no missions or story |
| Graphics mod | Mainly C++ and HLSL, on top of the dsf-enhanced ASI plugin | FSR, ambient occlusion, indirect lighting, reflections, facade relief, runtime texture replacement, in-game menu |
| Research tooling | Python, Lua, C++, Ghidra | Documents file formats, physics, and memory addresses; records forces from the running game; runs its compiled Lua mission scripts; compares images and driving with the original |

(source: wiki/sources/descriptions/Refilewski__ReDSF.md)

## Technical points

- **32-bit host, 64-bit helper:** the mod runs upscaling and post-processing for the 32-bit game in a separate 64-bit process. The summary does not say how frames are passed between the two processes.
- **Measured fidelity:** the engine's images and driving are compared with the original game, and forces are recorded while that game runs. This is the static/runtime split described in [[static-runtime-evidence]]. The summary gives no accuracy figures, so treat fidelity as a project goal with a test method, not a proven match.
- **Tooling is ahead of the engine:** the tools can run the game's compiled Lua mission scripts, but the engine itself has no missions.

(source: wiki/sources/descriptions/Refilewski__ReDSF.md)

## Relevance

Useful to game modders, reverse engineers, and engine developers studying game file formats, rendering injection, and the reimplementation of a closed-source engine. The source describes no cheat or anti-cheat function. (source: wiki/sources/descriptions/Refilewski__ReDSF.md)

The closest wiki neighbor is [[drig-race-driver]], another Rust racing-engine reimplementation that is checked against its original executable. On the mod side, [[gtaiv-eflc-fusionfix]] and [[gta4-rtx]] also use ASI loading to improve an older open-world driving game.

## Links

- Repo: https://github.com/Refilewski/ReDSF

## Related

[[drig-race-driver]] · [[gtaiv-eflc-fusionfix]] · [[gta4-rtx]] · [[reshade]] · [[static-runtime-evidence]] · [[overviews/game-engine]] · [[overviews/graphics-api]]
