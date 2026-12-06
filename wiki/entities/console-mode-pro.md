---
title: ConsoleMode Pro
kind: entity
topics: [graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/SLVRHND-CMD__ConsoleModePro.md
updated: 2026-12-06
confidence: medium
---

# ConsoleMode Pro

Standalone Windows application for console-style **frame pacing**, **display control**, and **in-process graphics interception** on PC games without external OSD tools such as RTSS. A **.NET 8 WPF** control center manages per-game profiles, launches titles, and coordinates native **C++20** components that inject a hook DLL via **MinHook** to intercept **DXGI**, **Vulkan**, and **OpenGL** present paths, upgrade DXGI swapchains, pace frames to precise targets, and render a **Dear ImGui** overlay with live telemetry. A companion module uses **NVIDIA NVAPI** and **AMD ADLX** to toggle and restore **G-Sync** and **FreeSync** safely. Optional upscaler deployment plus built-in frame interpolation and sharpening target offline and single-player scenarios where DLL injection is acceptable, with safeguards such as protected-process blocklists and awareness of common anti-cheat layouts. Useful for studying [[present-hook]] architecture, game process injection, and DXGI swapchain manipulation alongside legitimate latency and VRR tuning workflows. README: Native C++20 MinHook engine for DXGI Present/swapchain hooks across DX11, DX12, Vulkan, and OpenGL with in-process overlay and frame pacing. (source: wiki/sources/descriptions/SLVRHND-CMD__ConsoleModePro.md)

## Links

- Repo: https://github.com/SLVRHND-CMD/ConsoleModePro

## Related

[[present-hook]] · [[ingame-overlay]] · [[kiero]] · [[reshade]] · [[perfoverlay-supreme]] · [[swapchain-bottleneck]] · [[overviews/graphics-api]] · [[overviews/game-hacking]]