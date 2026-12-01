---
title: MMOD
kind: entity
topics: [game-hacking, reverse-engineering, game-engine]
sources:
  - wiki/sources/descriptions/Wverit__MMOD.md
updated: 2026-12-01
confidence: medium
---

# MMOD

**MMOD** (Wverit/MMOD) is a Windows **memory scanner and offline single-player modding workbench** built in **C++20** with **Qt 6**. It targets authorized local play: find, edit, and freeze in-game values, build pointer chains that survive restarts and updates, and export standalone hotkey trainers. The project **refuses attachment to games running anti-cheat**, positioning it for legitimate offline modding, trainer authoring, and hands-on memory analysis rather than multiplayer cheating. (source: wiki/sources/descriptions/Wverit__MMOD.md)

## Capabilities

- Cheat Engine–style **value scanning**, **pointer chains**, memory viewer, disassembler, and **Auto Assembler** code injection
- **Ghidra-based decompiler** integration and **Lua 5.4** scripting
- **Engine-specific introspection** for **Unreal Engine 4/5**, **Unity Mono and IL2CPP**, and **Godot 4** via named paths and in-process helpers instead of raw addresses alone
- **Game speed control**, **trainer export**, and an **MCP command-line interface** so AI agents can assist with scanning and scripting under explicit user approval

## Positioning

Listed under **Cheat → memory scanner** beside CE-style native workbenches such as [[cheat-engine]], [[pointer-lab]], [[zero-scanner]], and [[fahrenhack]]. Compared to cross-platform scanners like [[pymemory-editor]] or Rust [[zero-scanner]], MMOD bundles Qt desktop UI, multi-engine property browsers, Ghidra-backed decompilation, and trainer export in one offline Windows stack with an explicit anti-cheat attach refusal aligned with [[fahrenhack]].

## Links

- Repo: https://github.com/Wverit/MMOD

## Related

[[cheat-engine]] · [[pointer-lab]] · [[zero-scanner]] · [[fahrenhack]] · [[pymemory-editor]] · [[il2cpp]] · [[godot]] · [[overviews/game-hacking]] · [[overviews/game-engine]] · [[overviews/reverse-engineering]]