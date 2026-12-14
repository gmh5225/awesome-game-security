---
title: Neural Forge
kind: entity
topics: [graphics-api]
sources:
  - wiki/sources/descriptions/labj1987__neural-forge.md
updated: 2026-12-14
confidence: medium
---

# Neural Forge

Neural Forge is an application that runs NVIDIA's proprietary DLSS 5 neural-rendering network locally in Linux games. Written primarily in Rust with custom Vulkan compute shaders and a C++ backend, it utilizes a specialized Vulkan layer to execute the neural network on the GPU. For DLSS-enabled games, the tool hooks into custom Proton copies to process the frame before upscaling, while non-DLSS games have the network applied to the finished frame. It features a GUI settings application, a companion command-line interface, and diagnostic tools to help optimize real-time neural rendering and graphics quality for Linux gamers. (source: wiki/sources/descriptions/labj1987__neural-forge.md)

It interacts with custom Proton prefixes and copies to intercept and process rendering frames prior to the upscaling pass. It complements implicit Vulkan layers like [[vkhook]], which also handles OpenDLSS-NR (DLSS5) and ReShade chains on native Vulkan or Wine/Proton games, and fits alongside Linux Vulkan hooking and overlay tools such as [[vocem-overlay]], [[cyberpunk-better-shaders]], and [[vulkan-hook]].

## Links

- Repo: https://github.com/labj1987/neural-forge

## Related

[[vkhook]] · [[cyberpunk-better-shaders]] · [[vocem-overlay]] · [[vulkan-hook]] · [[overviews/graphics-api]]
