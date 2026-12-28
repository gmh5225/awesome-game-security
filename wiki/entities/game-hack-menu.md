---
title: Game Hack Menu
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/bobobebra__game-hack-menu.md
  - wiki/sources/README-categories.md
updated: 2026-12-28
confidence: medium
---

# Game Hack Menu

**Game Hack Menu** (bobobebra/game-hack-menu) is a collection of paste-in **JavaScript cheat panels** for browser HTML5 games. Each title has a single-file menu loaded from the Chrome DevTools console or a `javascript:` address-bar command, with no extension install. The menu injects a draggable on-page overlay, wraps or replaces game methods, and applies client-side changes. A page reload (F5) returns play to the unmodified client. (source: wiki/sources/descriptions/bobobebra__game-hack-menu.md)

Listed under README **Cheat**.

## Scope

Documented target web builds include 2048, Chrome Dino, Cookie Clicker, Geometry Dash Lite, Slope, Moto X3M, Snow Rider 3D, Agar.io, and Slither.io. Overlay controls cover client-side toggles such as god mode, time warp, score edits, undo, camera zoom, display options, and input macros. (source: wiki/sources/descriptions/bobobebra__game-hack-menu.md)

## Research framing

The repository is aimed at studying **client-side browser game reverse engineering** and how **untrusted page scripts** can hook local game state. Because the browser tab owns the running client, these menus illustrate the untrusted-client surface also discussed on [[game-quality-gates]] and [[engine-trust-boundaries]], beside userscript clients such as [[glotus-client]] and [[vape-rewrite]].

## Links

- Repo: https://github.com/bobobebra/game-hack-menu

## Related

[[glotus-client]] · [[vape-rewrite]] · [[krunker-loader]] · [[webcheat]] · [[game-quality-gates]] · [[overviews/game-hacking]] · [[overviews/cheat]]
