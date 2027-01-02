---
title: Project Zero
kind: entity
topics: [reverse-engineering, graphics-api, game-engine]
sources:
  - wiki/sources/descriptions/FZGX-Project__Project-Zero.md
  - wiki/sources/README-categories.md
updated: 2027-01-02
confidence: medium
---

# Project Zero

**Project Zero** (FZGX-Project/Project-Zero) is a native PC port of the Nintendo GameCube racing game *F-Zero GX* (GFZE01), built from decompiled source code. It targets Windows and Linux, with experimental macOS support. (source: wiki/sources/descriptions/FZGX-Project__Project-Zero.md)

## Architecture

- **Game logic:** written in C.
- **Platform layer and renderer:** written in C++20 on top of SDL3, replacing the console libraries and translating GX graphics calls to Vulkan or OpenGL.

(source: wiki/sources/descriptions/FZGX-Project__Project-Zero.md)

## Fidelity

The port reproduces the GameCube processor's floating-point arithmetic and checks race state against digests recorded from the original game to keep gameplay faithful. (source: wiki/sources/descriptions/FZGX-Project__Project-Zero.md)

## Features

- Higher resolutions and anti-aliasing
- Ultrawide races and unlocked frame rates
- Remappable controls
- Save backups

(source: wiki/sources/descriptions/FZGX-Project__Project-Zero.md)

## Scope and audience

Players must supply their own USA disc image for asset extraction. The project serves players who want to run the game natively on PC and reverse engineers studying GameCube decompilation and the game's documented subsystems. (source: wiki/sources/descriptions/FZGX-Project__Project-Zero.md)

## Positioning

Listed under **Cheat / RE Tools** (source: wiki/sources/README-categories.md). [[fzerogx-nx]] is a separate decompilation-based port of the same game for Nintendo Switch, while [[gamecube-webgpu]] runs GameCube software through emulation in the browser.

## Links

- Repo: https://github.com/FZGX-Project/Project-Zero

## Related

[[fzerogx-nx]] · [[gamecube-webgpu]] · [[gc-wii-game-fixes]] · [[blur-recomp]] · [[concepts/compatibility-layer]] · [[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
