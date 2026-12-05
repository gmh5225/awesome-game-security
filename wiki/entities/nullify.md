---
title: Nullify
kind: entity
topics: [anti-cheat, game-engine, game-hacking]
sources:
  - wiki/sources/descriptions/cokedupp__Nullify.md
updated: 2026-12-05
confidence: medium
---

# Nullify

**Nullify** is a **Luau** client-side anti-cheat **cloaking** framework for Roblox script executors. It disguises exploit threads as ordinary game code while exposing built-in diagnostics to confirm cloaking behavior—aimed at exploit developers and security researchers studying Roblox client anti-cheat (e.g. **Adonis**), tuning evasion, and tracing detections and kick reasons. (source: wiki/sources/descriptions/cokedupp__Nullify.md)

## Cloaking surface

Hooks **debug** introspection, scrubs shared globals of executor APIs, hides injected UI, blocks or logs client kicks, and runs a **watchdog** that restores settings when anti-cheat overwrites them. Tiered install profiles span stealth through full coverage.

## Research harness

Bundled **verify** and **bench** harnesses, remote-traffic spy rings, print/warn capture, connection auditing, optional **Kill**-method blocking, and manifest script diffs support repeatable measurement of what client AC can still observe.

## Loader tooling

Companion **loader**, **probe**, and **killswitch** scripts support remote payload delivery and integrity checks.

## Role

Offensive **Cheat** / Roblox executor lane—client-side evasion and instrumentation opposite defensive tooling such as [[xeno-dllre]], [[roblox-exploit-auditor]], and server-side Luau AC ([[volcano-ac]], [[acf]]). Complements movement and bypass research harnesses such as [[deadline-cheat-testanticheat]] and [[roblox-speed-tester]].

## Links

- Repo: https://github.com/cokedupp/nullify

## Related

[[byfron-bypass]] · [[xeno-dllre]] · [[wontree-rblx-dumper]] · [[roblox-exploit-auditor]] · [[deadline-cheat-testanticheat]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]