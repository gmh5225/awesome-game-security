---
title: gpui-hook
kind: entity
topics: [graphics-api, game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/KingRainbow44__gpui-hook.md
updated: 2026-12-08
confidence: medium
---

# gpui-hook

**gpui-hook** (KingRainbow44/gpui-hook) is a **Rust** `cdylib` that composites a **[GPUI](https://github.com/zed-industries/zed)** or **GPUI Kit** UI as an **in-process overlay** on a host **DirectX 11 or 12** window—conceptually similar to **hudhook** for Dear ImGui. The UI ships as a Windows DLL: **MinHook** detours on the DXGI swap chain, window input forwards into GPUI, and each frame composites through **custom HLSL shaders** and an **atlas-based renderer**, with **DXGI state isolation** on DX11 and **D3D11On12** for DX12 hosts. The repo bundles a small **process injector**, **DX11/DX12 test hosts** for local validation (including **Proton-oriented** scripts), and a **Kit component gallery**. Configurable capture modes, optional **dedicated rendering thread**, and an overlay API for visibility and input handling target game RE, tooling, and security research where a modern GPU UI must live inside a live graphics process without replacing the host renderer. (source: wiki/sources/descriptions/KingRainbow44__gpui-hook.md)

Sits in the DXGI Present internal-overlay lane beside ImGui-focused starters such as [[d3d12-hook-imgui]], cross-API frameworks such as [[ingame-overlay]], and Rust DX12 trainer overlays such as [[menyoo-dx12]].

## Architecture highlights

| Component | Role |
|-----------|------|
| MinHook + DXGI swap chain | Present-path hook and frame compositing surface |
| GPUI / GPUI Kit | Modern GPU UI toolkit (non-ImGui overlay stack) |
| HLSL + atlas renderer | Per-frame interface draw without host renderer replacement |
| DXGI state isolation / D3D11On12 | DX11 hook hygiene; DX12 host compatibility |
| Injector + test hosts | Local DXGI 11/12 hook validation and Proton scripts |

See [[present-hook]] for swap-chain Present interception patterns and [[frame-observation-boundary]] before attributing overlay artifacts.

## Links

- Repo: https://github.com/KingRainbow44/gpui-hook

## Related

[[present-hook]] · [[ingame-overlay]] · [[d3d12-hook-imgui]] · [[menyoo-dx12]] · [[kiero]] · [[console-mode-pro]] · [[overviews/graphics-api]] · [[overviews/game-hacking]]