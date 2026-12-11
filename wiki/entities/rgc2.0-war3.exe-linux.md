---
title: RGC2.0-war3.exe-Linux
kind: entity
topics: [anti-cheat, game-hacking, emulation]
sources:
  - wiki/sources/descriptions/SLAYER-CODE__RGC2.0-war3.exe-Linux.md
updated: 2026-12-11
confidence: high
---

# RGC2.0-war3.exe-Linux

`RGC2.0-war3.exe-Linux` is a collection of launchers, scripts, and custom runtime hooks designed to run Warcraft III and RankedGaming Client (RGC) on Linux under Wine or Proton compatibility environments. (source: wiki/sources/descriptions/SLAYER-CODE__RGC2.0-war3.exe-Linux.md)

Key features and technical mechanisms include:
- **Permission and DACL Modification:** Implements custom runtime hooks in C to dynamically modify discretionary access control lists (DACLs) in memory, bypassing permission boundaries and process-access restrictions like the W3104 process access denied error.
- **WebView2 Mouse Fixes:** Utilizes library preloading techniques to solve invisible mouse cursor issues inside client WebView2 panels under Wine/Proton.
- **UDP LAN Relay:** Includes custom scripts to capture and relay LAN game information packets via UDP across Linux networks.
- **Modern Linux Compositors:** Includes optimized launcher scripts for running classic multiplayer gaming clients under modern Wayland compositors.

## Links

- Repo: https://github.com/SLAYER-CODE/RGC2.0-war3.exe-Linux

## Related

[[overviews/emulation]] · [[concepts/compatibility-layer]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]
