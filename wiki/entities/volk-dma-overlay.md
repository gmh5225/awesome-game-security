---
title: VolkDMAOverlay
kind: entity
topics: [dma-attack, game-hacking, graphics-api, windows-kernel]
sources:
  - wiki/sources/descriptions/lyk64__VolkDMAOverlay.md
updated: 2026-11-29
confidence: medium
---

# VolkDMAOverlay

C++ **static library** that provides a **Dear ImGui** overlay on **DirectX 11** for DMA-driven on-screen visuals and configuration menus on the external cheat/analysis PC. Borderless topmost window with monitor selection, DXGI swap-chain rendering (optional VSync or tearing), and RAII-scoped frames using modern concurrency primitives. (source: wiki/sources/descriptions/lyk64__VolkDMAOverlay.md)

## Capabilities

- UI widgets: tabbed menus, toggles, sliders, color pickers, key binding controls
- **INI-backed** typed settings and named profiles stored as `.volk` files
- PNG textures via WIC; embedded **Noto Sans** typography with CJK fallbacks
- Builds with Visual Studio, **C++23**, vcpkg-linked ImGui Win32/DX11 backends

Designed as a companion to [[volk-dma]] so developers can ship polished external DMA tooling without rebuilding Win32/DirectX overlay plumbing. (source: wiki/sources/descriptions/lyk64__VolkDMAOverlay.md)

## Links

- Repo: https://github.com/lyk64/VolkDMAOverlay

## Related

[[volk-dma]] · [[imoverlay-dx11]] · [[dma]] · [[pcileech]] · [[overviews/dma-attack]] · [[overviews/graphics-api]] · [[overviews/game-hacking]]