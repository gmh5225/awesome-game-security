---
title: MeteorBounce
kind: entity
topics: [game-hacking, anti-cheat, reverse-engineering]
sources:
  - wiki/sources/descriptions/justadudeinbulgaria__MeteorBounce.md
  - wiki/sources/README-categories.md
updated: 2026-12-08
confidence: medium
---

# MeteorBounce

**MeteorBounce** ([justadudeinbulgaria/MeteorBounce](https://github.com/justadudeinbulgaria/MeteorBounce)) is an open-source **Minecraft Java Edition** utility client for **Fabric 26.2**, forked from **LiquidBounce** and extended through a unified “Frankenstein” layer that bridges **Meteor Client**, **Wurst**, **ThunderHack**, and **Baritone** capabilities behind one module stack. (source: wiki/sources/descriptions/justadudeinbulgaria__MeteorBounce.md)

## Implementation

Kotlin and Java on **Fabric** with large-scale **mixins** across rendering, networking, input, and gameplay; **Baritone** pathfinding; combat/movement automation; rotation and click-timing helpers; rich HUD tooling. **GPL-3.0** sources ship with **Ed25519-signed** releases.

## Anti-cheat–oriented tooling

Built-in components profile server-side checks, analyze ping and setbacks, enforce packet hygiene, and expose diagnostics—useful for studying how multi-source clients behave against Java server anti-cheat, not only for offensive modules. Optional **client spoofing** and companion-mod management extend protocol and identity experimentation.

## Automation and control

**MCP-style** commands plus boat and elytra automation pilots support scripted experimentation and external control surfaces alongside in-game modules.

## Research use

Reference for architects studying **multi-engine cheat-client** integration (LiquidBounce lineage + Meteor/Wurst bridges), mixin-heavy Java clients, and client-side AC profiling workflows—alongside Fabric peers such as [[cheat-minecraft]] and matrix-documented mods such as [[sunset-client]].

## Related

[[overviews/game-hacking]] · [[overviews/anti-cheat]] · [[minecraft-anticheat-list]] · [[cheat-minecraft]] · [[sunset-client]] · [[nocturne-client]]

## Links

- Repo: https://github.com/justadudeinbulgaria/MeteorBounce