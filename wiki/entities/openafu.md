---
title: OpenAFU
kind: entity
topics: [game-engine, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/raistlen007__OpenAFU.md
updated: 2027-01-02
confidence: medium
---

# OpenAFU

**OpenAFU** (raistlen007/OpenAFU) is an open-source engine reimplementation of the 1995 DOS game *Star Trek: The Next Generation - A Final Unity*. Written in C++20 with SDL3 and CMake, it runs the game natively on modern computers without DOSBox. It supports Windows and Linux, with experimental macOS support. (source: wiki/sources/descriptions/raistlen007__OpenAFU.md)

## Capabilities

The engine plays the original rooms, scripts, conversations, audio, films, and space combat from a user-supplied copy of the game, stored on disk or in a CD image. (source: wiki/sources/descriptions/raistlen007__OpenAFU.md)

| Mode | Behavior |
|------|----------|
| **Classic** | Faithful presentation of the original game |
| **Enhanced** (optional) | OpenGL-based mode with widescreen layouts, upscaling, a CRT filter, replacement ship models, shader-driven backdrops, and new cutscenes |

(source: wiki/sources/descriptions/raistlen007__OpenAFU.md)

## Reverse engineering and fidelity

The game's systems were rewritten after close study of the original executable. They are checked against a built-in x86 interpreter and a minimal DOS environment. The project also documents the game's file formats and scripting. (source: wiki/sources/descriptions/raistlen007__OpenAFU.md)

## Scope and audience

OpenAFU is aimed at players who want to revisit the game and also supports game preservation, reverse engineering, translation, and modding work. (source: wiki/sources/descriptions/raistlen007__OpenAFU.md)

## Positioning

Listed under **Game Engine → Source**. Like [[openallies]] and [[redsf]], it is a replacement engine that reads original game data and checks its behavior against the original. [[open-atrain4]] is another C++20/SDL3 project for a 1995 DOS game, and [[dreams-to-reality-re]] pairs format tooling with an SDL3 runtime for a 1990s PC title. See [[concepts/game-assets]].

## Links

- Repo: https://github.com/raistlen007/OpenAFU

## Related

[[concepts/game-assets]] · [[openallies]] · [[redsf]] · [[open-atrain4]] · [[dreams-to-reality-re]] · [[forest-blood]] · [[overviews/game-engine]] · [[overviews/reverse-engineering]]
