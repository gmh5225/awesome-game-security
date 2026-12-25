---
title: rusthud
kind: entity
topics: [graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/nixoslinuxb__rusthud.md
updated: 2026-12-25
confidence: high
---

# rusthud

**rusthud** (nixoslinuxb/rusthud) is a lightweight, pure Rust game performance overlay and system metric tracker for Linux. Unlike traditional performance overlays that rely on C or C++ dependencies, rusthud is written entirely in Rust, emphasizing safety, performance, and modern language features. It measures frame rates from inside the game process and renders a customizable real-time heads-up display (HUD) directly onto the game window. (source: wiki/sources/descriptions/nixoslinuxb__rusthud.md)

README category: Graphics API / Hook / Overlay.

## Core Features

- **Multi-API Support:** Uses a Vulkan implicit layer and an OpenGL `LD_PRELOAD` shim to hook into game rendering pipelines. This allows frame measurements and overlay rendering across both Vulkan and OpenGL titles on Linux. (source: wiki/sources/descriptions/nixoslinuxb__rusthud.md)
- **In-Process Measurement:** Performs in-process frame rate and frame timing measurements, yielding precise real-time statistics directly from the game's loop. (source: wiki/sources/descriptions/nixoslinuxb__rusthud.md)
- **Comprehensive System Monitoring:** Tracks and displays detailed CPU and GPU metrics alongside frame pacing information. (source: wiki/sources/descriptions/nixoslinuxb__rusthud.md)
- **Performance Tuning:** Includes customizable frame rate limiting, vsync controls, and performance logging features to assist gamers and developers in profiling hardware bottlenecks. (source: wiki/sources/descriptions/nixoslinuxb__rusthud.md)
- **Interactive Configuration:** Features an intuitive settings editor powered by `egui`, allowing real-time personalization of the HUD layout, tracked metrics, and overlay appearance. (source: wiki/sources/descriptions/nixoslinuxb__rusthud.md)

## Security & Architectural Positioning

In Linux game security and cheat research, in-process hooking serves as both a mechanism for UI injection and a detection surface for anti-cheat systems. 
1. **Implicit Vulkan Layers vs. Direct Hooking:** Instead of manually patching or hijacking the Vulkan loader's dispatch table, rusthud utilizes the native Vulkan implicit layer specification. This represents a standard, legitimate mechanism for utility injection, which is harder for anti-cheats to flag blindly compared to raw memory manipulation.
2. **`LD_PRELOAD` Shimming:** For OpenGL titles, it hooks function symbols by preloading a shared library, intercepting standard swap buffers paths. This is a common and observable dynamic-linking hook vector on Linux systems.
3. **Memory Safety:** By leveraging Rust, rusthud mitigates typical memory corruption and concurrency bugs (like race conditions on the render thread) that often affect complex C/C++ overlay wrappers such as [[entities/mumcord-ingame-overlay|mumcord-ingame-overlay]].

It fits into the broader ecosystem of Linux-based overlay frameworks and game profiling tools, such as the IPC-based [[entities/mumcord-ingame-overlay|mumcord-ingame-overlay]] and multi-backend hooking templates.

## Links

- Repository: https://github.com/nixoslinuxb/rusthud

## Related

[[overviews/graphics-api]] · [[concepts/present-hook]] · [[entities/mumcord-ingame-overlay]] · [[concepts/frame-observation-boundary]]
