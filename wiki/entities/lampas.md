---
title: Lampas
kind: entity
topics: [graphics-api, reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/formetaohy__Lampas.md
updated: 2026-12-06
confidence: medium
---

# Lampas

Rust modular workspace graphics debugger for **frame capture**, shell-based inspection, and faithful replay of a single rendered frame. It intercepts and records GPU API traffic across **Vulkan**, **Direct3D 12**, **Direct3D 11**, and **Metal** with low overhead and **ZSTD-compressed** capture files. The CLI emits concise, token-efficient reports for command buffers, shaders, resources, and frame timing; workflows include asset export, capture diffing, and replaying workloads without the original application. Dedicated capture, model, replay, and shader-reflection crates support deep analysis of rendering behavior. Suited to graphics engineers, reverse engineers, and security researchers who need reproducible, headless insight into how games and clients drive the GPU. (source: wiki/sources/descriptions/formetaohy__Lampas.md)

## Audience

Researchers automating multi-API frame capture and CLI-first shader/resource inspection beside GUI frame debuggers and RenderDoc-centric toolchains. (source: wiki/sources/descriptions/formetaohy__Lampas.md)

## Links

- Repo: https://github.com/formetaohy/lampas

## Related

[[overviews/graphics-api]] · [[overviews/reverse-engineering]] · [[frame-observation-boundary]] · [[rdc-cli]] · [[gpu-inspector]] · [[locum]] · [[capture-engine]]