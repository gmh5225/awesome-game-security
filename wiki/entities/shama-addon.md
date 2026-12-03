---
title: Shama Addon
kind: entity
topics: [game-hacking, anti-cheat]
sources:
  - wiki/sources/descriptions/Eabusham2__Shama-Addon.md
  - wiki/sources/README-categories.md
updated: 2026-12-03
confidence: medium
---

# Shama Addon

**Shama Addon** (Eabusham2/shama-addon) is a **GPLv3** **Fabric** extension for **Meteor Client** on **Minecraft Java Edition 1.21.11** that bundles roughly **one hundred** configurable client modules in a single jar. Written in **Java** with **Mixin**-based hooks and optional **Baritone** integration, it alters rendering, movement, combat, and world interaction on the client. Core capabilities include intelligence gathering for hidden bases, stashes, farms, and players through chunk data, packets, block patterns, and timing, alongside modules such as anti-anti-ESP, ore simulation, combat auras, flight helpers, and utilities that document which options spoof packets or positions versus read-only behavior. The project targets anarchy and competitive Minecraft play and serves as a practical reference for how game clients implement cheating features and how server anti-cheats respond to risky movement and rotation fakes. (source: wiki/sources/descriptions/Eabusham2__Shama-Addon.md)

README category: Cheat / game:minecraft.

## Architecture

| Component | Role |
|-----------|------|
| Meteor Client + Fabric | Host utility client and mod loader for **1.21.11** |
| Mixins | In-process bytecode hooks on render, movement, combat, and world code paths |
| Module catalog | ~100 toggles spanning intel, ESP, automation, and movement |
| Baritone (optional) | Pathing and world-navigation integration |
| Module docs | Labels distinguish packet/position spoofing from read-only intel |

## Anti-cheat interaction

Modules that **spoof movement, rotation, or packets** surface to server-side heuristics in plugins such as [[grim]], [[windfall-anticheat]], [[chanhne-dev-anticheat]], and [[ultimate-meteor-anticheat]], and to translation-key fingerprint probes such as [[key-value-checker]]. Read-only intel (chunk/packet/block-pattern analysis) sits closer to the information-overlay lane studied in clients such as [[vortex-client]] and QA mods such as [[anticheat-qa]]. Maintainer documentation of spoof vs read-only options helps researchers map client capability to detector families without treating every module as equivalent risk. (source: wiki/sources/descriptions/Eabusham2__Shama-Addon.md)

## Links

- Repo: https://github.com/eabusham2/shama-addon

## Related

[[dino-printer]] · [[vortex-client]] · [[lenrete-mod]] · [[epsilon]] · [[key-value-checker]] · [[ultimate-meteor-anticheat]] · [[anticheat-qa]] · [[overviews/game-hacking]] · [[overviews/anti-cheat]]