---
title: GPU Downgrader RS
kind: entity
topics: [graphics-api]
sources:
  - wiki/sources/descriptions/slaviktim13-creator__GPU-Downgrader-RS.md
updated: 2026-12-22
confidence: high
---

# GPU Downgrader RS

GPU-Downgrader-RS is a DirectX 12 and DXGI proxy DLL written in pure Rust that emulates lower-tier or older graphics cards during testing without requiring physical hardware changes. It intercepts DXGI factory creation and D3D12 device calls to spoof adapter identity, restrict and track video memory allocations with custom hooks, model the GTX 970 split memory pools, and clamp DirectX 12 hardware capabilities. The tool enables developers and security researchers to easily inspect how games, texture streaming systems, and fallback renderers handle low-spec environments and out-of-memory errors. (source: wiki/sources/descriptions/slaviktim13-creator__GPU-Downgrader-RS.md)

## Mechanism

- **DXGI/D3D12 Hooking & Spoofing:** Intercepts DXGI factory creation and D3D12 device calls to spoof adapter identity (e.g. emulating cards like GTX 960, 970, 1050 Ti) without physical hardware alterations.
- **Custom Memory Allocation Hooks:** Restricts and tracks video memory allocations, simulating low-spec or out-of-memory conditions.
- **Split Memory Modeling:** Accurately models the GTX 970's split memory pools (the 3.5GB + 0.5GB fast/slow partition).
- **Capability Clamping:** Clamps DirectX 12 hardware capability levels to test fallback rendering paths and texture streaming under low-spec conditions.
- **Configuration & Diagnostics:** Automatically generates an INI file for configuration and outputs a detailed diagnostic summary on process exit. (source: wiki/sources/descriptions/slaviktim13-creator__GPU-Downgrader-RS.md)

## Security and Testing Relevance

Useful for security researchers and game developers to test fallback renderers, analyze memory management vulnerabilities, investigate out-of-memory (OOM) handling in games and anti-cheats, and study GPU identity spoofing techniques that are often monitored or used to bypass hardware bans. (source: wiki/sources/descriptions/slaviktim13-creator__GPU-Downgrader-RS.md)

## Links

- Repo: https://github.com/slaviktim13-creator/gpu-downgrader-rs

## Related

[[present-hook]] · [[wiz3d]] · [[hwid-spoofing]] · [[frame-observation-boundary]] · [[overviews/graphics-api]]
