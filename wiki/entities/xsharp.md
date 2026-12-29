---
title: XSharp
kind: entity
topics: [game-engine, reverse-engineering]
sources:
  - wiki/sources/descriptions/sharivan__XSharp.md
updated: 2026-12-29
confidence: medium
---

# XSharp

**XSharp** (sharivan/XSharp) is a C#/.NET game engine and fan recreation of the Super Nintendo *Mega Man X* trilogy. It aims to reproduce the behavior of the original games and documents the reverse engineering used to check that. MIT. (source: wiki/sources/descriptions/sharivan__XSharp.md)

## Components

| Component | Scope |
|-----------|-------|
| Engine | Scripting, Source-style entity input/output system, developer console, demo recording and playback |
| Rendering | Direct3D 9, Direct3D 11, and OpenGL |
| Level editor | Includes Tiled map import |
| ROM extractors | Pull assets and 65C816 code from the original ROMs |
| AudioExtractor | Companion tool that works with SNES ROM audio and emulated audio state to extract and verify music and sound effects |

(source: wiki/sources/descriptions/sharivan__XSharp.md)

## Parity research

The repository holds extensive reverse engineering notes built from three kinds of evidence:

- Instruction and memory-write traces.
- Movie replays.
- Native-versus-managed comparisons, which set original game code against the C# implementation.

These are used to match player physics, enemy and boss logic, weapons, and camera behavior. (source: wiki/sources/descriptions/sharivan__XSharp.md)

The summary gives no coverage or accuracy figures. Treat parity as a documented goal with a test method, not a proven match, and check which routine a given trace covers before citing its behavior (see [[static-runtime-evidence]]).

## Relevance

Mainly useful for retro game reverse engineering, engine reimplementation, and accuracy testing against original game code. The source describes no cheat or anti-cheat function. (source: wiki/sources/descriptions/sharivan__XSharp.md)

Among the wiki's other SNES projects, [[harvest-moon-snes-decomp]] rewrites recompiled 65816 output as C with byte-identical behavior, and [[saga3]] exports ROM data and event scripts for a Go runtime. XSharp instead reimplements the game logic in a new managed engine. [[redsf]] is a comparable measured reimplementation for a PC game.

## Links

- Repo: https://github.com/sharivan/XSharp

## Related

[[harvest-moon-snes-decomp]] · [[saga3]] · [[zelda3]] · [[redsf]] · [[static-runtime-evidence]] · [[overviews/game-engine]] · [[overviews/reverse-engineering]]
