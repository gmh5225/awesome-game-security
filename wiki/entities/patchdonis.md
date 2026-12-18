---
title: Patchdonis
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/SynapticASYNC__Patchdonis.md
updated: 2026-12-18
confidence: medium
---

# Patchdonis

**Patchdonis** is a Luau script proof-of-concept designed to disable and bypass the **Adonis** anti-cheat system and its punishment mechanisms in Roblox games. It serves as a reference for security researchers and reverse engineers studying anti-cheat bypass techniques and exploit analysis within Luau-based environments. (source: wiki/sources/descriptions/SynapticASYNC__Patchdonis.md)

## Bypass Mechanism

Patchdonis functions through the following execution steps:
- **Registry Scanning**: Scans the execution registry to locate and terminate active anti-cheat threads running in the game.
- **Garbage Collection Filtering**: Leverages garbage collection filters to locate internal anti-cheat function tables.
- **Function Hooking**: Applies hooks to the discovered internal function tables to neutralize Adonis detection mechanisms and disable its punishment capabilities.

## Role

Offensive cheat-bypass lane—illustrates how user-space anti-cheat scripts on Roblox can be neutralized dynamically from within the same Luau context, complementary to cloaking frameworks like [[nullify]], defensive plugins like [[roblox-exploit-auditor]], and server-side Verification systems like [[simple-anticheat]] or [[volcano-ac]].

## Links

- Repo: https://github.com/SynapticASYNC/Patchdonis

## Related

[[nullify]] · [[roblox-exploit-auditor]] · [[simple-anticheat]] · [[volcano-ac]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]
