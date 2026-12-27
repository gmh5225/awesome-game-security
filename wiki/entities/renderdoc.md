---
title: RenderDoc
kind: entity
topics: [graphics-api, reverse-engineering]
sources:
  - wiki/sources/descriptions/baldurk__renderdoc.md
updated: 2026-12-27
confidence: high
---

# RenderDoc

RenderDoc is a comprehensive, open-source frame-capture based graphics debugger designed for debugging and analyzing 3D rendering applications and games. Written primarily in C++, the tool supports major graphics APIs such as Vulkan, Direct3D 11, Direct3D 12, OpenGL, and OpenGL ES on platforms including Windows, Linux, and Android. (source: wiki/sources/descriptions/baldurk__renderdoc.md)

## Core Features

- **Interactive Shader Debugging and Editing**: Allows developers and researchers to inspect and modify shader execution dynamically in real-time.
- **Pixel History Tracking**: Enables detailed tracking of how specific pixels are drawn, identifying which draw calls affected their final output.
- **Detailed Pipeline State Inspection**: Displays comprehensive information regarding bound resources, shaders, render targets, and pipeline configurations.
- **Mesh and Texture Viewers**: Provides spatial and logical visualization of vertex buffers, geometry, and textures at various pipeline stages.
- **Python API**: Supports extensive scripting for automating captures, exporting data, and developing custom rendering-analysis extensions.

## Relevance to Game Security

For graphics engineers, game developers, reverse engineers, and security researchers, RenderDoc serves as an essential utility for:
- **Analyzing Rendering Behavior**: Investigating how a game's renderer renders frames, constructs scenes, and applies post-processing.
- **Investigating Rendering-Related Security Concerns**: Studying custom shader payloads, analyzing draw-call and state manipulation, and testing anti-cheat overlays or screenshot-capture resistance.
- **Validating Render Pipeline Integrity**: Inspecting whether game hooks or translation layers faithfully forward graphics commands and shaders.

## Links

- Repo: https://github.com/baldurk/renderdoc

## Related

[[overviews/graphics-api]] · [[concepts/frame-observation-boundary]] · [[concepts/draw-call-hook]] · [[concepts/present-hook]]
