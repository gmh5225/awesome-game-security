---
title: Vesper
kind: entity
topics: [graphics-api, reverse-engineering, game-engine]
sources:
  - wiki/sources/descriptions/monte-alt__vesper.md
updated: 2026-11-30
confidence: medium
---

# vesper

**Vesper** ([monte-alt/vesper](https://github.com/monte-alt/vesper)) is a clean-room Windows x64 compatibility and DirectX 12 renderer-porting runtime for Xbox Series (Scarlett) executables the user supplies under strict asset and licensing constraints. It is implemented primarily in Rust as a modular workspace combining high-level emulation, PE loading, GPU command translation, and ahead-of-time shader conversion toward native PC D3D12 execution rather than per-frame shared-memory GPU emulation. (source: wiki/sources/descriptions/monte-alt__vesper.md)

The runtime ports console memory mapping, descriptors, indirect draws, barriers, and command lists to desktop Direct3D 12. CLI tools support inspection, census, replay, and telemetry-driven performance analysis. Targets researchers, reverse engineers, and graphics engineers studying Scarlett binaries, validating rendering behavior, and mapping console GPU workloads to PC D3D12—adjacent to [[mesia-unified]], [[velox]], and [[victory-fork]] in the Series retail-PE-on-Windows lane, not anti-cheat or live online security.

## Links

- Repo: https://github.com/monte-alt/vesper (README: Rust clean-room Windows x64 D3D12 compatibility and renderer-porting runtime for Xbox Series executables; BYO lawful dumps)

## Related

[[mesia-unified]] · [[velox]] · [[victory-fork]] · [[xenia]] · [[overviews/graphics-api]] · [[overviews/reverse-engineering]] · [[overviews/game-engine]]