---
title: Injector (the game)
kind: entity
topics: [game-hacking, anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/Vadosishe__injector_the_game.md
updated: 2026-12-06
confidence: medium
---

# Injector (the game)

**Injector** (Vadosishe/injector_the_game) is a planned retro **Godot 4** sandbox that simulates memory hacking inside a fictional live game world. Players hunt values in a shared virtual memory array, automate reads and writes through a budget-limited mini-**Python** AST interpreter, and try to evade a heuristic anti-cheat that watches memory desync plus suspicious aim and reaction patterns. (source: wiki/sources/descriptions/Vadosishe__injector_the_game.md)

## Planned architecture

Design docs call for virtual and shadow memory modules, a Cheat Engine–style scanner, tick-budget scripting VM, and dual **memory** and **behavior** heat meters that trigger round bans when thresholds are exceeded. Balance constants live in a centralized RefCounted core; headless **GUT** tests exercise the skeleton. (source: wiki/sources/descriptions/Vadosishe__injector_the_game.md)

## Current status

The repo ships a Godot project skeleton, architecture specifications, and tests; core gameplay systems are not implemented and development is **paused**. It targets game-security learners who want an interactive, self-contained setting for cheat development, anti-cheat logic, and reverse-engineering-style workflows—not live online title bypass. (source: wiki/sources/descriptions/Vadosishe__injector_the_game.md)

## Links

- Repo: https://github.com/Vadosishe/injector_the_game

## Related

[[re-dojo]] · [[intro-to-gamehacking]] · [[frida-orbit-lab]] · [[cheat-engine]] · [[mandragora]] · [[void-engine]] · [[overviews/game-hacking]] · [[overviews/anti-cheat]]