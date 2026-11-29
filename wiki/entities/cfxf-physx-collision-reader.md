---
title: cfxf-physx-collision-reader
kind: entity
topics: [game-engine, game-hacking, mobile-security, reverse-engineering]
sources:
  - wiki/sources/descriptions/LightSnow-x__cfxf-physx-collision-reader.md
updated: 2026-11-29
confidence: medium
---

# cfxf-physx-collision-reader

**C++17 static library** that captures **live PhysX rigid bodies and collision shapes** from the currently loaded game scene. Walks the **Messiah engine** object tree from a native **`IWorld`** pointer to enumerate levels, areas, entities, and per-body primitives (spheres, capsules, boxes, mesh shape metadata). Integration uses **caller-supplied memory-read and scene-resolve callbacks**, so it fits attached debuggers, injected helpers, or offline dumps of the same address space. **Build-specific structure offsets** and a **GNU Build ID** check tie snapshots to a known **Android ARM64** client binary (README: 超凡先锋 5.5). Researchers can map collision layouts, motion types, groups, and transforms **without parsing asset files** directly. (source: wiki/sources/descriptions/LightSnow-x__cfxf-physx-collision-reader.md)

Complements embedded middleware study via [[physx]] / [[physx-3-4]] when the analyst needs **runtime scene collision introspection** on a shipped Messiah mobile client rather than the OSS SDK tree. Pairs with Android memory-RE tooling ([[android-game-hacking]], [[kittymemory]], [[bnm-android]]) and physics-cheat research samples that consume live geometry (e.g. mobile aim/ESP prototypes reading world state).

## Links

- Repo: https://github.com/lightsnow-x/cfxf-physx-collision-reader

## Related

[[physx]] · [[physx-3-4]] · [[bullet3]] · [[android-game-hacking]] · [[bnm-android]] · [[world-to-screen]] · [[overviews/game-engine]] · [[overviews/game-hacking]] · [[overviews/mobile-security]] · [[overviews/reverse-engineering]]