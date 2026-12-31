---
title: Kanca
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/KamilAhmedov__Kanca.md
  - wiki/sources/README-categories.md
updated: 2026-12-31
confidence: medium
---

# Kanca

**Kanca** ([KamilAhmedov/Kanca](https://github.com/KamilAhmedov/Kanca)) is a Windows memory editor and trainer for offline, single-player games. It lets users find, change, and freeze in-game values such as gold, ammo, health, and materials. The desktop app is written in **Rust** with an **egui** / **eframe** interface. (source: wiki/sources/descriptions/KamilAhmedov__Kanca.md)

The README **Cheat / Debugging** listing describes it as a Windows Rust/egui memory scanner and trainer for offline single-player games, with value freeze, pointer search, and instruction patching. (source: wiki/sources/README-categories.md)

## Capabilities

- Exact and increased-or-decreased value scans
- Automatic pointer-path discovery so saved edits can survive process restarts
- **iced-x86** inspection of the instruction that writes a scanned value, with options to disable, rewrite, or limit that write to the player
- **F1–F12** hotkeys for toggling saved cheats
- Local storage of cheat tables and pointer results
- Bundled practice target and step-by-step tutorial for first-time users
- Optional localhost **MCP** interface so an AI assistant can help build cheats after user confirmation (source: wiki/sources/descriptions/KamilAhmedov__Kanca.md)

## Scope

The project is aimed at offline game modding and memory analysis and is limited to unprotected single-player titles. It refuses to attach to games guarded by [[easy-anti-cheat|EasyAntiCheat]], [[battleye|BattlEye]], [[vanguard|Vanguard]], and similar systems. (source: wiki/sources/descriptions/KamilAhmedov__Kanca.md)

It sits beside other Windows CE-style scanners and trainers such as [[cheat-engine]], [[cheatos]], [[apprentice]], [[ai-cheat-engine]], and [[pymemory-editor]].

## Links

- Repo: https://github.com/KamilAhmedov/Kanca

## Related

[[cheat-engine]] · [[cheatos]] · [[apprentice]] · [[ai-cheat-engine]] · [[pymemory-editor]] · [[simple-memory-editor]] · [[easy-anti-cheat]] · [[battleye]] · [[vanguard]] · [[overviews/cheat]] · [[overviews/game-hacking]]
