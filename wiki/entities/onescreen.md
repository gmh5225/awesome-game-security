---
title: OneScreen
kind: entity
topics: [game-hacking, graphics-api]
sources:
  - wiki/sources/descriptions/notyourcircle__OneScreen.md
updated: 2026-12-05
confidence: medium
---

# OneScreen

**Windows Electron** desktop app (TypeScript) that shows **live chat**, **donation alerts**, and **mediashare** video in transparent, **click-through** overlays on top of **borderless or windowed** games—aimed at single-monitor streamers who want chat visible without alt-tabbing or a phone. (source: wiki/sources/descriptions/notyourcircle__OneScreen.md)

## Features

Pulls feeds from major streaming platforms and donation services via simple **profile or overlay URLs** (no API keys). Exposes a **local HTTP browser source** for **OBS** integration. Per-source sizing, opacity, muting, **Windows content protection** to hide overlays from capture, on-screen layout editing, and global hotkeys. (source: wiki/sources/descriptions/notyourcircle__OneScreen.md)

## Security posture

Deliberately avoids **injecting into game processes** or **hooking game memory**—only separate top-level transparent windows above the game—positioned for typical **anti-cheat** expectations while serving **broadcast tooling** rather than cheat development. Contrast with in-process overlays via [[present-hook]]; optional capture exclusion aligns with [[anti-screenshot-capture]]. (source: wiki/sources/descriptions/notyourcircle__OneScreen.md)

## Links

- Repo: https://github.com/notyourcircle/OneScreen

## Related

[[crosshair-z]] · [[scorpio-crosshair]] · [[iris-overlay]] · [[foxo]] · [[frame-observation-boundary]] · [[concepts/obs-game-capture]] · [[overviews/game-hacking]] · [[overviews/anti-cheat]]