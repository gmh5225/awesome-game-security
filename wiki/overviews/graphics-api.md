---
title: Graphics API
kind: overview
topics: [graphics-api]
sources:
  - wiki/sources/skills/graphics-api.md
  - wiki/sources/README-categories.md
updated: 2026-12-09
confidence: high
---

Graphics APIs provide the interface between software applications and graphics hardware, enabling the rendering of 2D and 3D images. In game security, these APIs are often targeted for various purposes, including developing visual cheats (e.g., ESP, wallhacks) or for anti-cheat detection methods (e.g., screenshot capture, integrity checks on rendering calls).

## Major Graphics APIs
*   **DirectX:** Microsoft's collection of APIs for handling multimedia tasks, especially game programming on Windows and Xbox. It includes Direct3D for 3D graphics.
*   **OpenGL:** A cross-platform, cross-language API for rendering 2D and 3D vector graphics.
*   **Vulkan:** A low-overhead, cross-platform 3D graphics and compute API, offering more direct control over GPU hardware.

## Rendering
The process of generating an image from a model, often involving stages like geometry processing, rasterization, and shading. Security concerns arise when rendering pipelines are manipulated to gain unfair advantages.

## 3D Graphics
Techniques and algorithms for creating and manipulating three-dimensional images. This area is central to game visuals and a common target for modifications that alter the visual output or provide information not intended for the player.

## API Hooks and Overlays
Graphics APIs are frequently hooked to inject custom code, allowing for:
*   **Overlays:** Displaying information (e.g., player positions, item locations) on top of the game's rendered output.
*   **Graphical Modifications:** Altering how the game is rendered (e.g., removing fog, increasing brightness, rendering through walls).
Anti-cheat systems actively monitor for API hooking and unexpected rendering behavior.