---
title: ViceHook
kind: entity
topics: [game-hacking, xbox]
sources:
  - wiki/sources/descriptions/0x000NULL__vicehook.md
updated: 2026-12-19
confidence: high
---

# ViceHook

[[vicehook]] (developed by 0x000NULL) is an open-source script hook, `.asi` plugin loader, and trainer designed for *Grand Theft Auto VI* (offline story mode). It targets the Xbox Series build (specifically version 1.0.2.1) running on PC under Xbox compatibility layers.

## Key Features

*   **Plugin and Mod Loading:** Supports loading custom `.asi` plugins and mods, alongside scripting capabilities powered by Lua 5.4.
*   **ViceMenu:** A built-in trainer and mod menu that allows users to spawn entities, customize vehicles, and activate cheats.
*   **Native Console and Tracer:** Includes an in-game native function console and a script call tracer that logs script calls for reverse engineering and games research.
*   **Dynamic Engine Hooking:** Utilizes the MinHook library and dynamic byte pattern matching to locate engine functions dynamically without relying on hardcoded virtual addresses.

## Context and Compatibility

ViceHook operates under Xbox compatibility layers on PC. It works in conjunction with other tools in the GTA VI modding ecosystem, such as [[entities/vicerpf | vicerpf]] (also developed by 0x000NULL), which facilitates loading modified Grand Theft Auto VI RPF9 archives under similar compatibility environments.

(source: wiki/sources/descriptions/0x000NULL__vicehook.md)
