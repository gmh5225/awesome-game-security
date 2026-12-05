---
title: Ninja Gaiden 4 Guard Overlay
kind: entity
topics: [game-hacking, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/240409949__ninja-gaiden-4-guard-overlay.md
updated: 2026-12-05
confidence: medium
---

# Ninja Gaiden 4 Guard Overlay

**NG4GuardHUD** (240409949/ninja-gaiden-4-guard-overlay) is a **Win32 transparent overlay** for **Ninja Gaiden 4** that reads the running game process and surfaces the hidden **guard gauge** as remaining block count, per-segment meters, and **guard-break recovery** timing. Scope is **offline quality-of-life** and **combat-mechanic RE**, not online anti-cheat or multiplayer protection. (source: wiki/sources/descriptions/240409949__ninja-gaiden-4-guard-overlay.md)

## Shipped application

Built with **MSVC** from **C** using **GDI/GDI+** for the overlay window UI. Locates the player object via a **brief in-process code patch** that is **restored after discovery**—no persistent **DLL injection** and no modification of game install files. (source: wiki/sources/descriptions/240409949__ninja-gaiden-4-guard-overlay.md)

## Reference and tooling

A **Python** reference mirrors the same offsets and scanning logic. The `tools/` directory ships companion scripts for static disassembly, **differential memory scans**, player hooks, **pointer tracing**, and cross-references to reverse engineer guard-related structures in the executable. (source: wiki/sources/descriptions/240409949__ninja-gaiden-4-guard-overlay.md)

## Links

- Repo: https://github.com/240409949/ninja-gaiden-4-guard-overlay

## Related

[[ng2recomp]] · [[ngbrecomp]] · [[elden-ring-trainer]] · [[onescreen]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]]