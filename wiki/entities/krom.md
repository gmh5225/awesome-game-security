---
title: KROM Engine
kind: entity
topics: [game-engine, graphics-api]
sources:
  - wiki/sources/descriptions/oyname__KROM.md
updated: 2026-12-29
confidence: medium
---

# KROM Engine

**KROM Engine** (oyname/KROM) is an in-development C++20 game engine focused on render architecture and extensibility. A backend-agnostic core combines an entity component system with a render graph, while platform, renderer, and feature code sits in modular add-ons. It is released under the Mozilla Public License 2.0. (source: wiki/sources/descriptions/oyname__KROM.md)

## Components

| Area | What the source describes |
|------|---------------------------|
| Core | Entity component system and render graph, independent of any graphics backend |
| Graphics backends | DirectX 11, Vulkan, and WebGPU add-ons; HLSL shaders |
| Rendering | Forward+ and PBR shading, image-based lighting, GTAO, screen-space reflections, DDGI, meshlet culling, temporal anti-aliasing |
| Editor | Windows-based visual editor with scene editing, hierarchy and inspector, material and prefab tools, in-editor playtesting, C++ gameplay scripting, and game export |
| AI tooling | MCP server, plus an AI assistant backend for OpenAI-compatible services |
| Other modules | Jolt-based physics, miniaudio playback, skeletal animation with inverse kinematics, particles, in-game UI, 2D sprites and tilemaps, glTF import |

(source: wiki/sources/descriptions/oyname__KROM.md)

The two parts of the source differ slightly. The README entry lists only the DirectX 11 and Vulkan backends and names Split Radiance Cascades as the global illumination method; the summary adds WebGPU and names DDGI instead. The engine is still in development, so check the repository for the current state. (source: wiki/sources/descriptions/oyname__KROM.md)

## Relevance

KROM is aimed at game and graphics developers and is not a security tool. Security researchers can use it as a readable reference for how engine internals, rendering pipelines, and graphics API backends are structured. (source: wiki/sources/descriptions/oyname__KROM.md)

Two areas to read first, as wiki suggestions rather than claims from the source:

- **Backend add-ons:** follow one render-graph pass through the DirectX 11 and Vulkan backends, then compare it with a [[renderdoc]] capture. This shows which behavior belongs to the engine and which to the API, a useful distinction in [[draw-call-hook]] analysis.
- **MCP server, AI assistant, and add-ons:** treat the editor's agent interface and the add-on modules as separate surfaces, and check which of them reach exported games, following [[engine-trust-boundaries]]. The source does not describe the MCP server's transport, authentication, or tool permissions.

## Links

- Repo: https://github.com/oyname/KROM

## Related

[[lucia-engine]] · [[kotek]] · [[lumixengine]] · [[spartan-engine]] · [[wickedengine]] · [[kajiya]] · [[renderdoc]] · [[engine-trust-boundaries]] · [[overviews/game-engine]] · [[overviews/graphics-api]]
