---
title: Horizon
kind: entity
topics: [graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/naoano0415__Horizon.md
updated: 2026-12-21
confidence: medium
---

# Horizon

**Horizon** (naoano0415/Horizon) is an open-source, custom client DLL designed for the Universal Windows Platform (UWP) version of **Minecraft Education** (Minecraft Education 26.32). Written in **C++20**, the project utilizes **MinHook** for function hooking and **Dear ImGui** to build an interactive graphical user interface and heads-up display (HUD). (source: wiki/sources/descriptions/naoano0415__Horizon.md)

## Key Technical Features

- **Multi-API Swapchain Hooking** — Features automated detection for both **DirectX 11** and **DirectX 12** to dynamically hook game swap chains and render overlays seamlessly.
- **AppContainer Compatibility** — Specifically tailored to execute and draw overlays within the restricted UWP **AppContainer** sandbox environment, bypassing standard namespace and privilege constraints.
- **Modding & Diagnostics** — Serves as an educational base for Minecraft UWP reverse engineering, client-side HUD customization, and telemetry/state visualization.

## Links

- Repo: https://github.com/naoano0415/Horizon

## Related

[[overviews/graphics-api]] · [[overviews/game-hacking]] · [[concepts/present-hook]] · [[k0t1k-overlay]] · [[nxbox]]
