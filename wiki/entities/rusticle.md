---
title: Rusticle
kind: entity
topics: [game-hacking, graphics-api]
sources:
  - wiki/sources/descriptions/mazen-elmetwaly__rusticle.md
updated: 2026-12-19
confidence: high
---

# Rusticle

**Rusticle** (`mazen-elmetwaly/rusticle`) is a lightweight, customizable crosshair overlay application for Windows designed to run over video games without interfering with game processes. (source: wiki/sources/descriptions/mazen-elmetwaly__rusticle.md) Built in Rust with an **egui**-based user interface, the tool renders as a transparent, click-through, always-on-top window with minimal CPU and memory footprint. (source: wiki/sources/descriptions/mazen-elmetwaly__rusticle.md)

## Architecture & Features

To deliver a high-performance visual aid without triggering anti-cheat alerts, Rusticle integrates several key features:

- **egui Render Loop:** Uses the egui Rust GUI framework to draw high-fidelity reticles in a transparent HWND window. (source: wiki/sources/descriptions/mazen-elmetwaly__rusticle.md)
- **Active Window Detection:** Automatically detects the foreground game window and switches to weapon- or game-specific profiles. (source: wiki/sources/descriptions/mazen-elmetwaly__rusticle.md)
- **Multi-Layer Designer:** Allows users to build complex, layered custom crosshair designs with per-weapon slots. (source: wiki/sources/descriptions/mazen-elmetwaly__rusticle.md)
- **Fullscreen Optimization Support:** Compatible with Windows fullscreen optimizations to prevent frame drops or stutter during competitive gameplay. (source: wiki/sources/descriptions/mazen-elmetwaly__rusticle.md)

## Security Posture

Unlike overlay menus or cheats that intercept game pipelines, Rusticle maximizes safety and anti-cheat compatibility by operating completely out-of-process:

1. **No Graphics Hooking:** Does not detour swap-chain `Present` methods or hook DirectX/Vulkan/OpenGL graphics APIs, avoiding standard overlay scanners.
2. **No Code Injection:** Avoids injecting DLLs or launching threads inside the game's address space.
3. **No Process Memory Access:** Does not read or write game process memory, making it immune to process-handle diagnostics.
4. **No Input Simulation:** Avoids keyboard/mouse emulation, ensuring no behavioral detection triggers are tripped.

Rusticle serves as a reference model for out-of-process, overlay-based gaming aids that prioritize security boundaries by avoiding game process manipulation. Compare [[crosshair-z]], [[x-hair]], [[zerohair]], and [[scorpio-crosshair]]; apply [[frame-observation-boundary]] when evaluating transparent HWND overlay architectures.

## Related

[[crosshair-z]] · [[x-hair]] · [[zerohair]] · [[scorpio-crosshair]] · [[frame-observation-boundary]] · [[concepts/game-tools]] · [[overviews/game-hacking]]
