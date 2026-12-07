---
title: GamePulse
kind: entity
topics: [game-hacking, anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/Sun0rMoon__GamePulse.md
updated: 2026-12-07
confidence: medium
---

# GamePulse

**GamePulse** (Sun0rMoon) is a **Windows 10/11** desktop gaming utility that draws a **customizable in-game overlay**, manages **reversible PC tuning**, exposes **music controls**, and pairs with a **local Wi-Fi Android companion**—all **without injecting into game processes**. The stack is primarily **C# / WPF on .NET 8**, with a **Kotlin** Android client and **PowerShell / Inno Setup** installers. (source: wiki/sources/descriptions/Sun0rMoon__GamePulse.md)

## Detection and overlay model

Game **launch and exit detection** uses **`SetWinEventHook`** plus **limited process queries**, deliberately avoiding **DLL injection**, **in-process hooks**, and graphics-API layers so the design stays compatible with major stacks such as **EAC**, **BattlEye**, and **Vanguard**. The overlay is a **transparent external window** with themes, multiple sizes, and **global hotkeys**. (source: wiki/sources/descriptions/Sun0rMoon__GamePulse.md)

## Feature surface

- **Music:** **GSMTC** and **Spotify** playback controls with **OBS-oriented** output paths.
- **Libraries:** scans **Steam**, **Epic**, and **Riot** libraries and applies **per-game profiles**.
- **Boost / Process center:** **power plans**, **DNS benchmarking**, **telemetry** toggles, and **process whitelisting** framed to avoid disrupting protected titles.

Compare [[iris-overlay]], [[onescreen]], [[x-hair]], and [[glasspane]] for other no-inject external HUD lanes; present-hook internals such as [[present-hook]] sit on the opposite detection surface. (source: wiki/sources/descriptions/Sun0rMoon__GamePulse.md)

## Links

- Repo: https://github.com/Sun0rMoon/GamePulse

## Related

[[iris-overlay]] · [[onescreen]] · [[x-hair]] · [[glasspane]] · [[easy-anti-cheat]] · [[battleye]] · [[overviews/game-hacking]] · [[overviews/anti-cheat]]