---
title: ZeroHair
kind: entity
topics: [game-hacking, graphics-api]
sources:
  - wiki/sources/descriptions/roihan123__zerohair.md
updated: 2026-12-15
confidence: high
---

# ZeroHair

**ZeroHair** (`roihan123/zerohair`) is an anti-cheat-safe, zero-idle-CPU crosshair overlay and precision reticle customizer for Windows, written in pure native Rust. (source: wiki/sources/descriptions/roihan123__zerohair.md) By completely avoiding common detection vectors such as DLL injection, graphics API hooks, or game process memory access, ZeroHair provides a reliable and undetectable crosshair solution for competitive FPS games protected by major anti-cheat systems. (source: wiki/sources/descriptions/roihan123__zerohair.md)

## Architecture

Unlike typical in-game overlays that hook DirectX, OpenGL, or Vulkan swap chains (which anti-cheats actively monitor via integrity checks or screenshot capture), ZeroHair decouples its design to minimize its system footprint and detection surface:

- **Resident Daemon:** A lightweight Win32 background daemon that manages the actual crosshair rendering. It utilizes zero idle CPU and remains completely asleep during gameplay, preventing behavioral telemetry triggers. (source: wiki/sources/descriptions/roihan123__zerohair.md)
- **On-Demand UI Customizer:** A standalone configuration interface built on the **Slint** software-rendered UI framework. It runs on demand and communicates with the resident daemon via local Windows **Named Pipes**. (source: wiki/sources/descriptions/roihan123__zerohair.md)
- **High DPI & Alignment:** Features **PerMonitorV2** DPI awareness and an eight-times center-seam pixel loupe to ensure exact physical-pixel centering and symmetry calibration across multi-monitor setups. (source: wiki/sources/descriptions/roihan123__zerohair.md)

## Positioning & Anti-Cheat Evasion

By drawing on a dedicated, non-intrusive external window/overlay and using software-rendered Slint UI, ZeroHair bypasses classic overlay detection methods:
1. **No In-Process Hooks:** Avoids detouring game graphics functions (e.g., `Present`, `EndScene`, or swap-chain vtables), making it immune to standard hook scanners as described in [[present-hook]].
2. **No Memory Manipulation:** Does not open process handles to the game or scan/write game memory, bypassing process-handle tracking and memory integrity checks.
3. **Low-Telemetry Footprint:** The lightweight Win32 daemon stays asleep when not active, reducing CPU scheduling overhead and potential behavioral flags.

ZeroHair serves as a prime example of high-precision game utility design that maintains safety by adhering to strict OS boundaries rather than trying to subvert anti-cheat monitoring.

## Related

[[present-hook]] · [[concepts/game-tools]] · [[anti-screenshot-capture]] · [[overviews/graphics-api]] · [[overviews/game-hacking]]
