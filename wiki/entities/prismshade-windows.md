---
title: PrismShade for Windows
kind: entity
topics: [graphics-api, game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/sucaline__PrismShade-Windows.md
updated: 2026-12-29
confidence: medium
---

# PrismShade for Windows

**Direct3D 11** post-processing engine and in-game overlay for the [[entities/roblox | Roblox]] client. It applies ReShade-style shader effects without an installed copy of [[reshade]], and splits the work between a small in-process stub and a separate overlay process. GPL-3.0. (source: wiki/sources/descriptions/sucaline__PrismShade-Windows.md)

## Architecture

| Stage | Role |
|-------|------|
| Launcher | Tauri 2, Rust, React, and TypeScript app that manages the other components |
| Stub DLL | Native C++; manually mapped into the running x64 client; hooks the D3D11 context (render-target calls) and `Present` |
| Shared rings | Carry paired colour and depth buffers out of the client |
| Overlay process | Applies effects, optionally before the game draws its UI; hosts the Dear ImGui menu |
| Offset dumper | Runtime Roblox offset recovery with the Zydis disassembler; modules for RTTI scanning and resolving engine structures |

Effects are `.fx` files compiled in memory with `reshadefx`. Optional features include DLSS and FSR upscaling and frame generation, DXR 1.1 ray tracing through Direct3D 12 interop, and recording with offline rendering. (source: wiki/sources/descriptions/sucaline__PrismShade-Windows.md)

## Research context

The project is aimed mainly at players who want better visuals, but its injection, graphics hooking, and offset recovery code is relevant to reverse engineers and anti-cheat researchers. (source: wiki/sources/descriptions/sucaline__PrismShade-Windows.md)

- Moving effects and UI out of process does not make it hook-free: the client still holds a manually mapped module and D3D11 hooks, so the [[present-hook]] detection surface still applies. This is an inference from the described design, not a tested detection result.
- Manual mapping, hooks, and offset recovery also appear in cheats. Finding them alone does not separate a visual mod from a cheat.
- The source summary does not describe how the client's anti-tamper responds. Contrast [[roblox-external-base]], which reads client memory from outside and draws in its own overlay window.

## Links

- Repo: https://github.com/sucaline/PrismShade-Windows

## Related

[[reshade]] · [[macshade]] · [[vkhook]] · [[redsf]] · [[windows-game-shader-injector]] · [[present-hook]] · [[draw-call-hook]] · [[roblox-external-base]] · [[byfron-bypass]] · [[overviews/graphics-api]]
