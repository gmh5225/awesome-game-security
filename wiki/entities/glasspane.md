---
title: Glasspane
kind: entity
topics: [game-hacking, anti-cheat, graphics-api]
sources:
  - wiki/sources/descriptions/SusieeTheLinuxUser__glasspane.md
updated: 2026-12-02
confidence: medium
---

# Glasspane

**Glasspane** (SusieeTheLinuxUser) is a **Linux in-game overlay** similar to Overwolf: **click-through HUD panels** drawn above games **without hooking or injecting** into the game process. It is implemented in **Rust** and uses a **Wayland layer-shell** surface on the overlay layer with **GTK4**, **gtk4-layer-shell**, and **WebKitGTK 6** to render local HTML panels and native fallbacks. (source: wiki/sources/descriptions/SusieeTheLinuxUser__glasspane.md)

## Features

**Game detection** and session timing come from scanning `/proc` plus **Steam manifests**, with support for **Proton** and **Wine** titles, play-time history, pinned HUD mode, and **global hotkeys** through the **XDG GlobalShortcuts** portal. Primary target: **KDE Plasma 6** on Wayland. (source: wiki/sources/descriptions/SusieeTheLinuxUser__glasspane.md)

## Security posture

The design deliberately avoids **Vulkan or OpenGL layers**, **LD_PRELOAD**, and **memory reads** so titles protected by anti-cheat such as **EAC** and **BattlEye** are less likely to flag the tool. Aimed at Linux gamers and developers who want overlay utilities while staying outside typical cheat-detection surfaces. Compare [[x-hair]], [[scorpio-crosshair]], and [[iris-overlay]] for other no-inject external overlay lanes; Windows-centric trusted-recorder hijacks such as [[medal-overlay-framework]] differ in platform and trust model. (source: wiki/sources/descriptions/SusieeTheLinuxUser__glasspane.md)

## Links

- Repo: https://github.com/SusieeTheLinuxUser/glasspane

## Related

[[x-hair]] · [[scorpio-crosshair]] · [[iris-overlay]] · [[proton]] · [[easy-anti-cheat]] · [[overviews/game-hacking]] · [[overviews/anti-cheat]]