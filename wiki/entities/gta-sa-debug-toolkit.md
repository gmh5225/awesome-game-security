---
title: GTA-SA Debug Toolkit
kind: entity
topics: [game-testing, reverse-engineering, game-engine]
sources:
  - wiki/sources/descriptions/bushman74__GTA-SA_Debug_Toolkit.md
  - wiki/sources/README-categories.md
updated: 2026-12-31
confidence: medium
---

# GTA-SA Debug Toolkit

**GTA-SA Debug Toolkit** ([bushman74/GTA-SA_Debug_Toolkit](https://github.com/bushman74/GTA-SA_Debug_Toolkit)) is an automated in-process debug and test framework for **Grand Theft Auto: San Andreas**. It drives a running game through the script virtual machine, memory, and native functions so mechanics can be exercised with timed logs and crash evidence. README lists it under **Game Testing**. (source: wiki/sources/descriptions/bushman74__GTA-SA_Debug_Toolkit.md)

## Architecture

A **C++17** native DLL runs inside the game process and exposes a **loopback TCP JSON** command server. **Python** tools launch game instances, dispatch requests on the game window thread, and run smoke tests plus broader campaign suites. Coverage in the summary includes vehicles, weapons, interiors, missions, animations, pickups, and optional multiplayer probes. (source: wiki/sources/descriptions/bushman74__GTA-SA_Debug_Toolkit.md)

Symbol and layout metadata is resolved at runtime rather than from hardcoded offsets. Control stays on the game thread and does not use keyboard or mouse emulation. The current documented target is the **sa_modern** x86-64 build. (source: wiki/sources/descriptions/bushman74__GTA-SA_Debug_Toolkit.md)

## Audience

The project is aimed at reverse engineers, engine reimplementers, and major-mod developers who need scriptable, repeatable coverage of GTA San Andreas internals. It sits beside GTA:SA reimplementation work such as [[gta-reversed-modern]] and [[gta-sa-unreal]], and beside other in-game test harnesses such as [[kenshi-automation-harness]] and [[pz-devharness]], rather than trainer or cheat-menu samples. (source: wiki/sources/descriptions/bushman74__GTA-SA_Debug_Toolkit.md)

## Links

- Repo: https://github.com/bushman74/GTA-SA_Debug_Toolkit

## Related

[[concepts/game-testing]] · [[overviews/game-development]] · [[overviews/game-engine]] · [[overviews/reverse-engineering]] · [[gta-reversed-modern]] · [[gta-sa-unreal]] · [[mtasa-blue]] · [[kenshi-automation-harness]] · [[pz-devharness]]
