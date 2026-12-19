---
title: GGD-ModMenu
kind: entity
topics: [mobile-security, game-hacking, game-engine]
sources:
  - wiki/sources/descriptions/huyfefe368-source__GGD-ModMenu.md
updated: 2026-12-19
confidence: high
---

# GGD-ModMenu

An **iOS mod menu and tweak** for the mobile game *Goose Goose Duck*, designed as an injectable dynamic library (dylib). It demonstrates runtime IL2CPP hooking, dynamic API resolution, and anti-cheat bypasses on Unity-based iOS games. (source: wiki/sources/descriptions/huyfefe368-source__GGD-ModMenu.md)

## Core Features

- **Runtime IL2CPP Resolution:** Uses dynamic IL2CPP API resolution to find and modify Unity game classes, fields, and behaviors at runtime, avoiding hardcoded offsets.
- **Theos Build System:** Developed in Objective-C++ using the Theos build system for iOS tweak compilation.
- **In-Game Modifications:** Offers speed hacks, role revealing, full map vision, and an ESP overlay displayed through a native UIKit interface on iOS.
- **Anti-Cheat Bypass:** Demonstrates techniques for bypassing client-side integrity checks and anti-cheat mechanisms in Unity iOS builds. (source: wiki/sources/descriptions/huyfefe368-source__GGD-ModMenu.md)

This repository serves as a valuable resource for mobile reverse engineering, iOS dynamic library injection research, and studying the security of Unity/IL2CPP mobile games.

## Links

- Repo: https://github.com/huyfefe368-source/GGD-ModMenu

## Related

[[overviews/mobile-security]] · [[concepts/il2cpp]] · [[goose-goose-duck-hack]] · [[overviews/game-hacking]] · [[overviews/game-engine]]
