---
title: mumcord-ingame-overlay
kind: entity
topics: [graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/Mumcord__ingame-overlay.md
updated: 2026-12-15
confidence: high
---

# mumcord-ingame-overlay

**Mumcord In-Game Overlay** (`Mumcord/ingame-overlay`) is a Rust-based library that provides a high-performance, crash-safe, and non-interactive in-game overlay for Linux games. It leverages platform-specific hook mechanisms across both Vulkan and OpenGL renderers to draw overlay HUDs or status displays directly over game frames. (source: wiki/sources/descriptions/Mumcord__ingame-overlay.md)

## Core Mechanisms

The framework operates via two main injection and hooking pipelines:
*   **Vulkan Implicit Layer:** Registers as a Vulkan implicit layer to automatically intercept and hook Vulkan frame presentations (`vkQueuePresentKHR`) without modifying the game's executable or requiring manual DLL injection. (source: wiki/sources/descriptions/Mumcord__ingame-overlay.md)
*   **OpenGL Hooking:** Employs an `LD_PRELOAD` shared library hook to intercept OpenGL API functions (e.g., `glXSwapBuffers`) at startup under Linux. (source: wiki/sources/descriptions/Mumcord__ingame-overlay.md)

## IPC & Threading Architecture

To maintain decoupling, performance, and stability:
*   **Local IPC Channel:** Establishes an out-of-process architecture using **abstract Unix sockets** to transmit overlay images from a separate rendering application to the game process. (source: wiki/sources/descriptions/Mumcord__ingame-overlay.md)
*   **Non-Blocking Background Thread:** Overlay decoding and rendering take place on a dedicated background thread. This ensures that any network, IPC, or rendering delay in the overlay application cannot block the game's main render loop or trigger performance spikes. (source: wiki/sources/descriptions/Mumcord__ingame-overlay.md)
*   **Non-Interactive & Crash-Safe:** Designed specifically to be robust and crash-safe, operating entirely non-interactively to serve as a reliable HUD. (source: wiki/sources/descriptions/Mumcord__ingame-overlay.md)

## Game Security & Research Value

From a game security and anti-cheat perspective, `mumcord-ingame-overlay` serves as a practical, open-source reference for:
*   **Linux Hooking Techniques:** Demonstrating the use of Vulkan implicit layers and `LD_PRELOAD` as injection vectors, which are common targets for both legitimate overlays and offensive Linux-based cheats.
*   **IPC-Driven Rendering:** Showcasing how to draw external telemetry or ESP HUDs without allocating overlay memory or running UI engines directly within the game's primary execution threads.

## Links

- Repo: https://github.com/Mumcord/ingame-overlay

## Related

[[present-hook]] · [[ingame-overlay]] · [[vulkan-hook]] · [[gpui-hook]] · [[universalhookx]] · [[overviews/graphics-api]] · [[overviews/game-hacking]]
