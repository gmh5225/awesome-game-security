---
title: vkPost
kind: entity
topics: [graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/KowabungaOfficial__vkPost.md
updated: 2026-12-30
confidence: medium
---

# vkPost

Linux post-processing layer that continues the **vkBasalt** project. It covers native Vulkan games, DirectX games running through DXVK and VKD3D-Proton, and OpenGL / OpenGL ES games. It is aimed mainly at Linux and Steam Deck players who want to change how games look. (source: wiki/sources/descriptions/KowabungaOfficial__vkPost.md)

## Architecture

| Part | Role |
|------|------|
| Implicit Vulkan layer | Draws effects into each frame before it is presented; also covers Direct3D games once DXVK or VKD3D-Proton has translated them to Vulkan |
| Preloaded OpenGL library | Does the same job for OpenGL and OpenGL ES games |
| Settings app and Steam Deck plugin | Python and TypeScript front ends |

The core is mainly C++ with GLSL and ReShade FX shaders. (source: wiki/sources/descriptions/KowabungaOfficial__vkPost.md)

## Features

- **Sharpening:** CAS, FSR 1, and NVIDIA Image Scaling.
- **Anti-aliasing:** FXAA, SMAA, CMAA2, and temporal anti-aliasing.
- **Colour:** LUTs, debanding, colour correction, Auto HDR, HDR tone mapping, and colourblind filters.
- **External shaders:** ReShade FX shaders and RetroArch slang presets.
- **Frame-level features:** upscaling, motion-estimated frame generation, depth buffer capture, and a frame rate limiter.
- **Operation:** in-game settings menu, per-game configs, live reloading, and crash handling that disables the layer so the game can continue.

(source: wiki/sources/descriptions/KowabungaOfficial__vkPost.md)

## Research context

The source is a useful reference for Vulkan layers, OpenGL hooking, swapchain interception, and in-game overlays. (source: wiki/sources/descriptions/KowabungaOfficial__vkPost.md)

- [[vkhook]] is the closest neighbour: also a Linux implicit Vulkan layer with ReShade `.fx` chains and depth capture, but centred on OpenDLSS-NR. vkPost adds an OpenGL path and RetroArch presets.
- [[rusthud]] and [[mumcord-ingame-overlay]] pair the same two entry points (implicit layer plus OpenGL preload) for HUDs and overlays instead of image effects.
- Depth capture and in-process frame modification are also building blocks of visual cheats, so a loaded layer or preloaded library alone does not separate a visual mod from a cheat. This is an inference from the described design; the source summary does not say how any anti-cheat treats vkPost.

## Links

- Repo: https://github.com/KowabungaOfficial/vkPost

## Related

[[vkhook]] · [[reshade]] · [[neural-forge]] · [[rusthud]] · [[mumcord-ingame-overlay]] · [[vocem-overlay]] · [[cyberpunk-better-shaders]] · [[proton]] · [[present-hook]] · [[frame-observation-boundary]] · [[overviews/graphics-api]]
