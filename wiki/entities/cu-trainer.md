---
title: CU Trainer
kind: entity
topics: [game-hacking, game-engine]
sources:
  - wiki/sources/descriptions/casualexpie__cu-trainer.md
updated: 2026-12-05
confidence: medium
---

# CU Trainer

**Ultra Paradise CU:Trainer** (casualexpie/cu-trainer) is an open-source standalone trainer for the Unity title *Casualties: Unknown*. It exposes CU Cheats-style options, a live health view, debugging tools, themes, and auxiliary features from one desktop application. (source: wiki/sources/descriptions/casualexpie__cu-trainer.md)

## Architecture

- **Windows:** C-based **UltraPara** loader drops **`version.dll`** beside the game for DLL search-order sideload, injecting a **C#** in-process payload compiled against the title’s managed assemblies.
- **Linux / macOS:** **Avalonia** (.NET 8) UI pairs with a **[[bepinex]]** plugin that reuses the same cheat definitions.
- **Runtime hooks:** **Harmony** patches with **MonoMod** and **Mono.Cecil** for managed detours and IL tooling.

Harmony logic can suppress the game’s built-in **cheat flags** so single-player trainer use avoids achievement and save **“cheated”** markers; features auto-disable when a multiplayer mod is detected. The repo targets players and researchers who want readable source for a full stack spanning sideload injection, in-process Unity hooks, and cross-platform mod hosting—not online anti-cheat evasion.

## Links

- Repo: https://github.com/casualexpie/cu-trainer

## Related

[[bepinex]] · [[ddgacreg]] · [[super-dll-hijack]] · [[windows-dll-hijacking]] · [[apprentice]] · [[railroader-cheat-menu]] · [[concepts/il2cpp]] · [[overviews/game-hacking]] · [[overviews/game-engine]]