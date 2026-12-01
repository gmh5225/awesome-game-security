---
title: UMBRAL
kind: entity
topics: [game-hacking, anti-cheat, windows-kernel, reverse-engineering]
sources:
  - wiki/sources/descriptions/scandicbo7__umbral.md
  - wiki/sources/README-categories.md
updated: 2026-12-01
confidence: medium
---

# UMBRAL

**UMBRAL** (scandicbo7/umbral) is a published Windows source archive for **ROB RUN** research: a full stack spanning BYOVD manual mapping, a 22-IOCTL kernel driver, layered external overlay, IL2CPP utilities, and extensive Easy Anti-Cheat field notes. (source: wiki/sources/descriptions/scandicbo7__umbral.md) (source: wiki/sources/README-categories.md)

## Stack

- **Loader** — maps an unsigned driver through a vulnerable signed third-party driver (`iqvw64e.sys` lane), then cleans post-map traces; pairs with [[byovd]] / [[kdmapper]]-family mapper study. (source: wiki/sources/descriptions/scandicbo7__umbral.md)
- **NocturneCore driver** — IOCTL surface for cross-process memory read/write, stealth-oriented behavior, and controlled kernel code execution. (source: wiki/sources/descriptions/scandicbo7__umbral.md)
- **Overlay** — ESP-style HUD via layered GDI windows (README also tags D3D11 overlay paths). (source: wiki/sources/descriptions/scandicbo7__umbral.md)
- **Tools** — C and Rust helpers for IL2CPP export dumping, read-only class discovery, and batched memory reads through the driver channel. (source: wiki/sources/descriptions/scandicbo7__umbral.md)

## Documentation & build

Bundled write-ups cover observed **EasyAntiCheat** kernel and service behavior (including Focus-related telemetry notes). Builds use C and Rust sources plus PowerShell scripts targeting MSVC and the Windows SDK. (source: wiki/sources/descriptions/scandicbo7__umbral.md)

## Research framing

Aimed at game security research, anti-cheat analysis, reverse engineering, and kernel-mode experimentation on **authorized lab systems**—not production cheat deployment guidance. (source: wiki/sources/descriptions/scandicbo7__umbral.md)

## Links

- Repo: https://github.com/scandicbo7/umbral [ROB RUN sources: iqvw64e BYOVD manual map, 22-IOCTL kernel driver, D3D11 overlay, IL2CPP tooling, and EAC/Focus write-ups with telemetry]

## Related

[[easy-anti-cheat]] · [[byovd]] · [[kdmapper]] · [[il2cpp]] · [[dayz-esp]] · [[overviews/game-hacking]] · [[overviews/anti-cheat]] · [[overviews/windows-kernel]] · [[overviews/reverse-engineering]]