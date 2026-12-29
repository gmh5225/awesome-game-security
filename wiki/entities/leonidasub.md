---
title: LeonidaSub
kind: entity
topics: [game-hacking, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/Rakanrkk__LeonidaSub.md
updated: 2026-12-29
confidence: medium
---

# LeonidaSub

In-process subtitle plugin for the offline single-player mode of *Grand Theft Auto VI* (build 1.0.2.1). It adds real-time captions for car radio, song lyrics, pedestrian conversations, and police radio, plus a dispatch information card. Written mainly in Rust, with Python scripts for packaging and testing. MIT. (source: wiki/sources/descriptions/Rakanrkk__LeonidaSub.md)

## Architecture

| Part | Role |
|------|------|
| Loading | [[vicehook]] ASI plugin on Windows, Wine/Proton, and macOS compatibility layers; native PengVIn shared library on Linux and Steam Deck |
| State collection | Native function calls and read-only memory probes at build-specific offsets for audio playback state, speaker positions, and wanted status |
| Matching | Audio identifiers and timing looked up in SQLite subtitle databases |
| Rendering | DirectComposition, layered windows, or ViceHook textures; Vulkan overlay canvas on Linux |
| User features | Head-tracked captions, HDR support, in-game settings panel, 15 interface languages |
| Tooling | Cross-platform installer, updater, and diagnostic tools |

(source: wiki/sources/descriptions/Rakanrkk__LeonidaSub.md)

## Research context

The project is aimed at players and modders who want fuller accessibility and localization. Its documented memory anchors, audio-state analysis, and overlay techniques are also a reference for game reverse engineering and in-process modding. (source: wiki/sources/descriptions/Rakanrkk__LeonidaSub.md)

- The offsets are tied to build 1.0.2.1, so they should be treated as unverified on any other build.
- Memory probes are described as read-only, but the plugin still runs inside the game process and calls native functions. This differs from out-of-process captioning tools such as [[foxo]], which reads the screen with OCR.
- Speaker positions and wanted status are game state that cheats also read. Reading them does not by itself separate an accessibility mod from a cheat. This is an inference from the described design, not a tested detection result.

## Links

- Repo: https://github.com/Rakanrkk/LeonidaSub

## Related

[[vicehook]] · [[vicerpf]] · [[vicesuite]] · [[kerosene-cheat-deck]] · [[foxo]] · [[concepts/game-tools]] · [[concepts/compatibility-layer]] · [[overviews/game-hacking]]
