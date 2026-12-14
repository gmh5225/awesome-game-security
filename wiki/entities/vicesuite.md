---
title: ViceSuite
kind: entity
topics: [graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/PEVsufferer__ViceSuite.md
updated: 2026-12-14
confidence: high
---

# ViceSuite

**ViceSuite** (PEVsufferer) is an open-source suite of six lightweight modding utilities and overlay tools designed for DirectX 12 games on 64-bit Windows environments. It is primarily built to facilitate single-player game modification, debugging, and crash diagnostics. (source: wiki/sources/descriptions/PEVsufferer__ViceSuite.md)

## Component Architecture

ViceSuite consists of six distinct, coordinated utilities:

1. **ASI Plugin Loader:** Simplifies the loading of custom gameplay scripts and ASI plugins into DirectX 12 games.
2. **Offline Trainer Overlay:** An in-game graphical menu for toggling game variables, cheats, and modification states.
3. **Cinematic Freecam:** Grants users free camera control to capture in-game cinematic shots or explore game environments.
4. **Performance Telemetry HUD:** Displays real-time framerates, frame times, and system resource performance statistics.
5. **In-Vehicle Digital Dashboard:** Adds an immersive dashboard display complete with an interactive car radio player.
6. **GPU-Fault Crash Analyzer:** Diagnostics tool to capture GPU exceptions and crash states, expediting mod development debugging.

## Technical Mechanisms

- **DirectX 12 Hooking:** Intercepts rendering pipeline calls via coordinated DirectX 12 hooks, enabling visual overlays and HUD integration without creating display conflicts.
- **Window Subclassing:** Uses customized Win32 window procedures (`WndProc`) to capture inputs and route them gracefully between the game and mod overlays.
- **Unified UI:** Shares styling across elements to provide a coherent visual user experience.
- **PowerShell-Based Mod Manager:** Features an interactive PowerShell management script to facilitate the installation, configuration, and toggling of individual components.

## Links

- Repo: https://github.com/PEVsufferer/ViceSuite

## Related

[[overviews/graphics-api]] · [[overviews/game-hacking]]
