---
title: wallbang-rust
kind: entity
topics: [game-hacking, game-engine, graphics-api]
sources:
  - wiki/sources/descriptions/xant1nne__wallbang-rust.md
updated: 2026-11-30
confidence: medium
---

# wallbang-rust

Multi-crate **Counter-Strike 2** internal client implemented in **Rust** (xant1nne), described as a modular rewrite of an existing C++ codebase for **Windows x64** and **Source 2**. The **Cargo workspace** splits configuration, core game systems, combat and ESP feature modules, **DXGI/DX11** UI rendering, **Lua** scripting, **VPK** asset loading, and a loader that embeds and injects the main DLL via **manual mapping**. Runtime work relies on pattern scanning, memory hooks, signature and offset catalogs, and optional **world-material hooks** tied to Source 2 scene rendering. Aimed at game security researchers, reverse engineers, and anti-cheat developers who want a concrete Rust example of modern FPS cheat architecture, injection, and in-process feature design. (source: wiki/sources/descriptions/xant1nne__wallbang-rust.md)

Complements Rust internal scaffolds such as [[cstrike2-hack]], C++ CS2 bases such as [[cs2-cheat-base]] and [[asphyxia-cs2]], and offset tooling such as [[cs2-dumper]] as a full workspace-spanning internal research corpus.

## Architecture highlights

| Component | Role |
|-----------|------|
| Workspace crates | Config, core systems, combat/ESP, UI, Lua, VPK, loader |
| Pattern scan + hooks | Dynamic offsets, in-process interception |
| DXGI/DX11 UI | In-game menu on the D3D11 presentation path |
| Lua scripting | Feature scripting and extension surface |
| VPK loader | Source 2 packaged asset access |
| Manual-map loader | Embeds and injects the feature DLL |

## Links

- Repo: https://github.com/xant1nne/wallbang-rust

## Related

[[overviews/game-hacking]] · [[overviews/graphics-api]] · [[overviews/game-engine]] · [[cstrike2-hack]] · [[cs2-cheat-base]] · [[asphyxia-cs2]] · [[cs2-dumper]] · [[present-hook]] · [[draw-call-hook]] · [[wizard-loader]] · [[manual-mapping-dll-injector]]