---
title: Gluon
kind: entity
topics: [game-hacking, graphics-api, reverse-engineering]
sources:
  - wiki/sources/descriptions/douglasjunior__gluon.md
updated: 2026-12-08
confidence: medium
---

# Gluon

**Gluon** is a free, open-source **Steam compatibility layer** for **Apple Silicon** Macs that runs Windows-only **single-player** titles from the stock **macOS Steam** client after a one-time, reversible install. It stacks **Wine** and **Proton-era** components—including **lsteamclient**, **DXVK**, **DXMT**, and **vkd3d-proton**—behind a **Swift** setup app and launcher plus native **C** enabler/shim code that hooks into Steam, locates and patches **steamclient**, and synchronizes binary anchors on macOS. Players get **DirectX 9–12** support (optional **Apple Game Porting Toolkit** for DirectX 12), **Steam Cloud** and overlay integration, and per-game quirk handling without replacing game binaries. The project suits Mac gamers who want **Proton-like** behavior inside official Steam and developers or researchers studying how a full compatibility layer integrates with the Steam client and wraps Windows game processes. (source: wiki/sources/descriptions/douglasjunior__gluon.md)

Sits in the macOS **Wine / native Steam compatibility** lane beside CrossOver-oriented tools such as [[gptk-patcher-tool]] and [[crossover-patcher]], unified-store launchers such as [[obelisk]], and library triage skills such as [[mac-game-library-advisor]]—focused on stock Steam integration and steamclient shim research rather than anti-cheat bypass tooling.

## Links

- Repo: https://github.com/douglasjunior/gluon

## Related

[[gptk-patcher-tool]] · [[crossover-patcher]] · [[obelisk]] · [[mac-game-library-advisor]] · [[proton]] · [[apple-silicon-port-factory]] · [[are-we-anti-cheat-yet]] · [[overviews/game-hacking]] · [[overviews/graphics-api]] · [[overviews/reverse-engineering]]