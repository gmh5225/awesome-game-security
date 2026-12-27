---
title: Lucia Engine
kind: entity
topics: [game-engine, graphics-api]
sources:
  - wiki/sources/descriptions/luciaengine__lucia-engine.md
updated: 2026-12-27
confidence: medium
---

# Lucia Engine

**Lucia Engine** (luciaengine/lucia-engine) is a general-purpose 2D and 3D game engine with a full visual editor, a standalone player, and a web library for running engine content in the browser. It is written mainly in C++ and built with CMake. (source: wiki/sources/descriptions/luciaengine__lucia-engine.md)

## Components

| Area | What the source describes |
|------|---------------------------|
| Core | Entity component system; physics, navigation, and audio |
| Rendering | Configurable render graph with a Forward+ pipeline; GLSL shaders; OpenPBR-style materials; global illumination probes; cluster and hierarchical level of detail; terrain, ocean, and sky |
| Animation | Animation graphs with humanoid retargeting |
| Editor | Visual logic and material graphs, prefabs, tile maps, package management, version control integration, scene collaboration; UI built from UXML and CSS files |
| Debugging | Debug server with RenderDoc and Nsight Graphics capture hooks |
| Web | TypeScript layer that exposes the engine to web pages, including a renderer bridge for three.js |
| Build targets | Exporters for web, mobile, and Steam Deck |

(source: wiki/sources/descriptions/luciaengine__lucia-engine.md)

The README entry adds details that the summary does not mention: C++20, a GPU-driven Vulkan/Metal renderer, an archetype-based ECS, and hot-reloadable C# scripting. Check these against the repository before relying on them. (source: wiki/sources/descriptions/luciaengine__lucia-engine.md)

## Relevance

Lucia Engine is aimed at game and graphics developers and is not a security tool. Researchers can use it as a reference for how a modern engine structures its entities, assets, and rendering. (source: wiki/sources/descriptions/luciaengine__lucia-engine.md)

Two areas to read first, as wiki suggestions rather than claims from the source:

- **Render graph and capture hooks:** compare the pass structure in source with a [[renderdoc]] capture to practice identifying pipeline stages, which is the first step in [[draw-call-hook]] analysis.
- **Debug server, scene collaboration, and web layer:** check which of these are present in shipped builds and what input they accept, following [[engine-trust-boundaries]]. The source does not describe their transport or authentication.

## Links

- Repo: https://github.com/luciaengine/lucia-engine

## Related

[[luth]] · [[lumos]] · [[lumixengine]] · [[spartan-engine]] · [[wickedengine]] · [[three-js]] · [[renderdoc]] · [[engine-trust-boundaries]] · [[overviews/game-engine]] · [[overviews/graphics-api]]
