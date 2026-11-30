---
title: Wolf CE
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/wolfyrion__Wolf-CE.md
updated: 2026-11-30
confidence: medium
---

# Wolf CE

**Wolf CE** (wolfyrion/Wolf-CE) is a native **Linux** memory scanner, debugger, and trainer for changing values in running games, including titles under **Wine** and **Proton**. It is implemented in **C++20** with **Qt 6** and **CMake**. (source: wiki/sources/descriptions/wolfyrion__Wolf-CE.md)

## Cheat Engine compatibility

The tool loads **Cheat Engine table** files with their **Lua** and **Auto Assembler** scripts, and adds engine-specific readers for **Unity**, **Unreal**, **Godot**, **.NET**, and several other common runtimes.

## Feature surface

Pointer scans, breakpoints, disassembly, emulator cheat formats, trainer authoring, an optional **MCP server**, and an **AI-assisted** workflow. Automated tests and fuzzing cover parsers of untrusted table and script data.

## Positioning

Authors target **single-player** play, reverse engineering, and learning. The project is explicitly **not** designed to bypass anti-cheat or evade detection in online games.

README category: Linux memory scanner, debugger, and trainer for native and Wine/Proton games; CE tables with Lua/Auto Assembler and engine-specific targets.

## Links

- Repo: https://github.com/wolfyrion/Wolf-CE

## Related

[[cheat-engine]] · [[pince]] · [[pika]] · [[ferret]] · [[archmod]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]]