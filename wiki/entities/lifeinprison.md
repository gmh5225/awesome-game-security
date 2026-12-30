---
title: LifeInPrison
kind: entity
topics: [game-hacking, anti-cheat]
sources:
  - wiki/sources/descriptions/luaraph__LifeInPrison.md
updated: 2026-12-30
confidence: medium
---

# LifeInPrison

**LIP Menu** (`luaraph/LifeInPrison`) is a Roblox Luau executor script that adds an in-game cheat overlay for the *Life in Prison* experience and its official test place. The project is written in Lua and is meant to run inside third-party Roblox script executors. (source: wiki/sources/descriptions/luaraph__LifeInPrison.md)

README lane: Cheat — Luau executor cheat menu for Life in Prison (Roblox) with ESP, aim features, and an in-game UI.

## Claimed capabilities

The description lists overlay and gameplay advantages at a feature-category level:

- Player ESP (boxes, names, health, distance, tracers, skeletons, optional chams)
- Camera aim assistance and silent aim
- Weapon statistic modifiers
- Fly and speed movement, plus location teleports
- Cosmetic gun skins and staff watchlisting
- Hooks intended to interfere with local anti-cheat checks so those advantages can run

A startup checker verifies that the executor exposes the APIs the menu expects before the overlay loads. The script also inspects client data tables and remotes. (source: wiki/sources/descriptions/luaraph__LifeInPrison.md)

## Research context

This repo is a per-title example of a Roblox client-side executor menu: drawing or GUI overlay, combat and movement advantages, and claimed interference with local anti-cheat checks. It sits beside other Roblox executor scripts such as [[kazyalcheat-roblox-visuals]] and client-side Luau anti-cheat research such as [[patchdonis]].

## Links

- Repo: https://github.com/luaraph/LifeInPrison

## Related

[[roblox]] · [[kazyalcheat-roblox-visuals]] · [[patchdonis]] · [[overviews/game-hacking]] · [[overviews/cheat]]
