---
title: Windows Game Shader Injector
kind: entity
topics: [graphics-api, game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/xeno646__windows-game-shader-injector.md
updated: 2026-11-29
confidence: medium
---

# Windows Game Shader Injector

Open-source Windows graphics runtime that DLL-injects into games and video applications to apply real-time post-processing and custom shader effects. C/C++ implementation hooks **Direct3D 9–12**, **OpenGL**, and **Vulkan** via MinHook-based API interception, with an ImGui overlay for in-game configuration. Ships an FX effect language and compiler, depth-aware rendering helpers, and a native add-on API with sample modules for API tracing, shader/texture dump or replace, and similar runtime inspection—not a cheat menu framework, but shares the same user-mode graphics injector surface studied by anti-cheat and pipeline RE. (source: wiki/sources/descriptions/xeno646__windows-game-shader-injector.md)

## Links

- Repo: https://github.com/xeno646/windows-game-shader-injector

## Related

[[reshade]] · [[shader-injector]] · [[game-lag-reducer]] · [[draw-call-hook]] · [[present-hook]] · [[windows-process-injection]] · [[imgui]] · [[kiero2]] · [[overviews/graphics-api]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]]