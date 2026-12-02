---
title: Vaxel Game Translator
kind: entity
topics: [game-hacking, game-engine, anti-cheat]
sources:
  - wiki/sources/descriptions/AmrEmirate__vaxel-game-translator.md
updated: 2026-12-02
confidence: high
---

# Vaxel Game Translator

**Vaxel Game Translator** (AmrEmirate/vaxel-game-translator) is a Windows desktop app that shows **real-time translated game subtitles** on a **transparent click-through overlay**. It is catalogued as a localization / accessibility tool that can operate either with **in-process subtitle hooks** (offline or permissive titles) or an **OCR-only profile** for online games protected by anti-cheat. (source: wiki/sources/descriptions/AmrEmirate__vaxel-game-translator.md)

## Architecture

- **Host:** C# on **.NET 8** with **WPF** UI
- **Translation packs:** SQLite stores with **SHA-256–keyed** lookups for sub-millisecond string resolution
- **IPC:** **Named pipe** channel between engine adapters and the overlay host
- **Pack builder:** Python tooling to assemble distributable translation packs (source: wiki/sources/descriptions/AmrEmirate__vaxel-game-translator.md)

## Engine adapters

- **Unity:** **BepInEx** + **Harmony** hooks on **TextMeshPro** subtitle text, forwarding strings to the named pipe
- **Unreal Engine:** **UE4SS** Lua script path for subtitle capture (source: wiki/sources/descriptions/AmrEmirate__vaxel-game-translator.md)

Hooked paths trade lower latency and deterministic text for **in-process injection** surface—relevant when comparing to pure external OCR stacks such as [[foxo]].

## Anti-cheat-safe mode

Profiles can force an **OCR-only** path: **Windows screen capture** plus **Windows.Media.Ocr**, with **no DLL injection, memory reads, or in-process hooks**—intended for anti-cheat–protected online titles where hook-based localization is unsafe. (source: wiki/sources/descriptions/AmrEmirate__vaxel-game-translator.md)

## Links

- Repo: https://github.com/AmrEmirate/vaxel-game-translator

## Related

[[foxo]] · [[bepinex]] · [[unity-runtime-analysis-agent]] · [[ferret]] · [[tft-ocr-bot]] · [[overviews/game-hacking]] · [[overviews/game-engine]] · [[overviews/anti-cheat]]