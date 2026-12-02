---
title: Roblox Script MDs
kind: entity
topics: [game-hacking, reverse-engineering, anti-cheat]
sources:
  - wiki/sources/descriptions/cvt2s__Roblox-Script-MDs.md
  - wiki/sources/README-categories.md
updated: 2026-12-02
confidence: medium
---

# Roblox Script MDs

**cvt2s** maintains per-experience **markdown reconnaissance guides** for popular Roblox shooter titles. Each guide documents **client-side architecture** derived from live **decompiled Luau**, aimed at reverse engineers, game-security analysts, and researchers studying Roblox FPS networking, integrity controls, and client exploit surface. (source: wiki/sources/descriptions/cvt2s__Roblox-Script-MDs.md)

## Arsenal guide

- Module map across hundreds of client scripts.
- Custom **NetClient** binary networking stack and **HitPart** wire formats.
- **Client-authoritative damage** and bullet models.
- Practical notes on raycast hooks, team checks, and absent anti-cheat behavior.

## BloxStrike guide

- Controller and component layout catalog.
- **Lag-compensation** hit prediction paths.
- **BufferCodec**-backed security remotes.
- Weapon, camera, and enumerated **remote event** surfaces.

## Role vs live dumpers

Static, human-readable corpora complement injectable Luau dumpers such as [[wontree-rblx-dumper]] (live decompile, remote call graphs, in-session logging). Pair with Windows externals such as [[roblox-external-base]], defensive executor RE such as [[xeno-dllre]], server-side Luau AC samples such as [[encryptic-roblox-anti-cheat]], and movement validation harnesses such as [[roblox-speed-tester]].

## Links

- Repo: https://github.com/cvt2s/Roblox-Script-MDs

## Related

[[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[wontree-rblx-dumper]] · [[roblox-external-base]] · [[byfron-bypass]] · [[roblox-exploit-auditor]]