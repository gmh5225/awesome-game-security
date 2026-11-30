---
title: Cross-Game Recoil Control
kind: entity
topics: [game-hacking, anti-cheat, graphics-api]
sources:
  - wiki/sources/descriptions/LegendaryGaoZheng__Cross-Game-Recoil-Control.md
updated: 2026-11-30
confidence: medium
---

# Cross-Game Recoil Control

**Legendary Recoil Assistant** (LegendaryGaoZheng) is an open-source **Windows** desktop program for cross-title shooter input automation: recoil compensation, weapon-swap timing, breath-hold handling, and related assists driven by configurable **global hotkeys**. The project was rewritten in **C#** and **WPF** on **.NET** (successor to an earlier **AutoHotkey v2** script) and ships as a self-contained executable with bilingual UI, saved profiles, trajectory preview, JSON import/export, and a **rule engine** for custom input logic. Optional **screen-based triggers** use **DXGI Desktop Duplication** through **Vortice** for low-latency color and region matching, with **GDI** capture as fallback. Documented game targets include **CS2**, **PUBG**, and **Delta Force**. The stack combines user-mode input hooks, synthetic mouse movement, and GPU-accelerated desktop capture—useful as a concrete reference for anti-cheat detection engineering, macro/recoil regularity analysis, and external automation threat modeling. (source: wiki/sources/descriptions/LegendaryGaoZheng__Cross-Game-Recoil-Control.md)

## Architecture highlights

| Component | Role |
|-----------|------|
| WPF / .NET UI | Bilingual desktop app, profiles, trajectory preview |
| Global hotkeys | Toggle recoil, weapon swap, breath-hold, custom rules |
| Synthetic mouse | Scripted recoil compensation patterns |
| Vortice + DXGI duplication | Primary low-latency screen color/region triggers |
| GDI fallback | Capture when DXGI path is unavailable |
| JSON profiles | Import/export and per-game weapon settings |

## Links

- Repo: https://github.com/LegendaryGaoZheng/Cross-Game-Recoil-Control

## Related

[[overviews/game-hacking]] · [[overviews/anti-cheat]] · [[overviews/graphics-api]] · [[autohotkey-l]] · [[r6-assist-menu-setup]] · [[auto-aim]] · [[mousedetection]] · [[input-provenance]] · [[ai-aimbot-detection]]