---
title: OpenDX
kind: entity
topics: [graphics-api, reverse-engineering]
sources:
  - wiki/sources/descriptions/EduApps-CDG__OpenDX.md
updated: 2026-12-03
confidence: medium
---

# OpenDX

Open-source **native DirectX implementation for Linux** (EduApps-CDG/OpenDX). C/C++ CMake codebase that maps Direct3D 9 and 12, DXGI, D3D shader compilation, and setup utilities onto **DRM/libdrm** GPU backends (Intel, AMD, Nouveau), with GTK 4 for tooling and **DMA-BUF**-based presentation. Includes diagnostic utilities such as dxdiag and documented benchmark workflows comparing behavior and performance against Wine+DXVK and native Windows DirectX—intended to run DirectX games **without Wine-style compatibility emulators**. Useful for Linux graphics-stack study, porting, and mapping DirectX API contracts onto Linux drivers and compositors. README catalog: DirectX Compatibility. (source: wiki/sources/descriptions/EduApps-CDG__OpenDX.md)

## Stack notes

| Layer | Role |
|-------|------|
| D3D9 / D3D12 / DXGI | User-mode API surface |
| Vendor DRM backends | Intel / AMD / Nouveau rendering |
| DMA-BUF | Cross-process / compositor presentation |
| dxdiag + benchmarks | Diagnostics vs Wine+DXVK / Windows |

## Links

- Repo: https://github.com/EduApps-CDG/OpenDX

## Related

[[cnc-ddraw]] · [[dxwrapper]] · [[capture-engine]] · [[openvoodoo]] · [[legacy-game-launcher]] · [[frame-observation-boundary]] · [[overviews/graphics-api]]