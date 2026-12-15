---
title: KMA
kind: entity
topics: [anti-cheat, game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/ozandurmus__KMA.md
updated: 2026-12-15
confidence: medium
---

# KMA

**KMA** (ozandurmus) is a C-based DLL injection tool and game automation framework for the MMORPG *Knight Online*. It implements low-level Win32 API techniques—such as process search, remote DLL thread injection, and direct memory reading/writing—to inspect and manipulate the game client. The project includes a standalone launcher, a custom injector, a network protocol handler, and a bot engine supporting memory scanning, auto-battle, auto-potion consumption, auto-looting, and basic anti-cheat evasion targeting Wellbia **XIGNCODE3** (`xhunter1.sys`). (source: wiki/sources/descriptions/ozandurmus__KMA.md)

It serves as an educational reference for developers and security researchers studying memory-based game instrumentation, DLL injection, user-mode evasion, and anti-cheat reverse engineering.

## Links

- Repo: https://github.com/ozandurmus/KMA

## Related

[[xigncode3-bypass]] · [[xigncode3-bypass-alternative]] · [[axhunter]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]
