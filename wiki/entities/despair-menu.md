---
title: despair-menu
kind: entity
topics: [graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/MmAllocateIndependentPages__despair-menu.md
updated: 2026-12-13
confidence: medium
---

# despair-menu

**despair-menu** (MmAllocateIndependentPages/despair-menu) is a C++ graphical user interface menu base and transparent overlay designed for game modification tools and trainers using **Dear ImGui** and **DirectX 11**. It utilizes a fullscreen borderless Win32 window with per-pixel alpha transparency and toggleable click-through behavior controlled by the INSERT key. Key features include a multi-tab layout, customized widgets, a toast notification system, draggable keybind panels, and integrated FreeType rendering for clean typography. (source: wiki/sources/descriptions/MmAllocateIndependentPages__despair-menu.md)

It serves as an educational reference for developers learning how to construct non-intrusive game overlays, implement customized GUI controls, and manage DirectX graphics states. Sits in the **external overlay** lane, avoiding in-process [[present-hook]] injection by drawing onto a separate transparent topmost window.

## Links

- Repo: https://github.com/MmAllocateIndependentPages/despair-menu

## Related

[[imgui]] · [[present-hook]] · [[imoverlay-dx11]] · [[imgui-external-overlay]] · [[overviews/graphics-api]] · [[overviews/game-hacking]]
