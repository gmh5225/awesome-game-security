---
title: PBZ Hook
kind: entity
topics: [game-hacking, game-engine, graphics-api, reverse-engineering]
sources:
  - wiki/sources/descriptions/kaixenberg__pbz-hook.md
updated: 2026-12-30
confidence: medium
---

# PBZ Hook

**PBZ Hook** (kaixenberg/pbz-hook) is an unofficial in-game overlay and plugin engine for the PC DirectX 12 build of *Phantom Blade Zero*. It loads as a `version.dll` beside the game executable and follows a Script Hook-style split between a game-wide C++ runtime and drop-in trainer plugins. (source: wiki/sources/descriptions/kaixenberg__pbz-hook.md)

## Architecture

The runtime hooks DirectX 12 to draw a Dear ImGui menu, exposes Unreal Engine reflection and game-thread function calls, and provides byte-pattern search, code hooks, patches, and crash-safe memory access so plugins can be rebuilt and reloaded while the game is running. An included trainer uses that API for single-player gameplay modifications such as god mode, resource edits, and movement options. The project also ships a plugin SDK plus Python tools for memory scanning, minidumps, and frame capture. HDR overlay compositing, logging, and Docker-based MinGW-w64 cross-compilation support reverse engineering and game-modding work on this title. (source: wiki/sources/descriptions/kaixenberg__pbz-hook.md)

## Positioning

Sits in the title-specific Unreal overlay/trainer lane beside generic DX12 ImGui starters such as [[d3d12-hook-imgui]] and UE SDK dumpers such as [[zircon-ue-dumper]] and [[dumper-7]] on the [[unreal-object-model]] surface. Proxy-DLL load via `version.dll` matches other in-game cheat menus such as [[valheim-mod-ru]] and [[cu-trainer]]; the DX12 ImGui overlay path is the same Present-hook research surface as [[present-hook]].

## Links

- Repo: https://github.com/kaixenberg/pbz-hook

## Related

[[present-hook]] · [[imgui]] · [[d3d12-hook-imgui]] · [[unreal-object-model]] · [[zircon-ue-dumper]] · [[dumper-7]] · [[valheim-mod-ru]] · [[cu-trainer]] · [[overviews/cheat]] · [[overviews/game-hacking]] · [[overviews/game-engine]] · [[overviews/graphics-api]]
