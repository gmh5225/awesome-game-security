---
title: ModernWarfare2-Cpp-External
kind: entity
topics: [game-hacking, graphics-api, anti-cheat]
sources:
  - wiki/sources/descriptions/Ckateowm__ModernWarfare2-Cpp-External.md
  - wiki/sources/descriptions/ByeTheng__ModernWarfare2-Cpp-External.md
updated: 2026-12-14
confidence: medium
---

# ModernWarfare2-Cpp-External

**ModernWarfare2-Cpp-External** (Ckateowm/ModernWarfare2-Cpp-External, ByeTheng/ModernWarfare2-Cpp-External) is a C++ **internal cheat DLL** for **Call of Duty: Modern Warfare II** (also referred to as Modern Warfare 2). Despite the repo name, it injects in-process, hooks the game's **DirectX 11/12 swap-chain Present** path via **Kiero** (or direct D3D hooks), and renders an **ImGui** overlay for ESP (boxes, skeletons, names, distance, visibility), aimbot (bone selection, velocity prediction, FOV, smoothing), and misc features (no recoil, proximity warning, custom crosshair). **MinHook** handles API interception; separate offset paths cover **Battle.net** and **Steam** clients. Evasion-oriented techniques include lazy imports, XOR string obfuscation, and assembly-level/direct syscalls for mouse input simulation and game behavior manipulation. It serves as a practical reference for reverse engineering, game security research, anti-cheat analysis, and memory manipulation techniques. (sources: wiki/sources/descriptions/Ckateowm__ModernWarfare2-Cpp-External.md, wiki/sources/descriptions/ByeTheng__ModernWarfare2-Cpp-External.md)

Sits in the COD MWII in-process lane beside [[warzone-internal]], [[modern-warfare-warzone-cheat]], and [[warzone-mw-internal]] as a D3D11/12 Kiero + MinHook internal with dual-client offset handling and explicit evasion tradecraft.

## Feature modules

| Module | Role |
|--------|------|
| ESP | Boxes, skeletons, names, distance, visibility checks |
| Aimbot | Bone selection, velocity prediction, FOV targeting, smoothing |
| Misc | No recoil, proximity warning, custom crosshair |
| Present hook | Kiero/Direct3D swap-chain hook; ImGui overlay (D3D11/12) |
| Evasion | Lazy imports, XOR strings, assembly-level direct syscalls for input |

## Links

- Repo (Ckateowm): https://github.com/ckateowm/modernwarfare2-cpp-external
- Repo (ByeTheng): https://github.com/ByeTheng/ModernWarfare2-Cpp-External

## Related

[[warzone-internal]] · [[modern-warfare-warzone-cheat]] · [[warzone-mw-internal]] · [[kiero]] · [[ntminhook]] · [[present-hook]] · [[world-to-screen]] · [[overviews/game-hacking]] · [[overviews/graphics-api]]
