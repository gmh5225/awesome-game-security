---
title: Forest Blood
kind: entity
topics: [game-engine, graphics-api, reverse-engineering]
sources:
  - wiki/sources/descriptions/4cecoder__forest-blood.md
updated: 2027-01-02
confidence: medium
---

# Forest Blood

**Forest Blood** (4cecoder/forest-blood) is an unofficial, open-source reimplementation of the engine for the survival game *The Forest*, written in the Blood programming language. It loads assets from a user-owned copy of the original Unity 5.6 game and renders the island with OpenGL 4.6. It runs natively on Linux without Unity, Mono, Wine, or Proton. (source: wiki/sources/descriptions/4cecoder__forest-blood.md)

## Capabilities

| Component | Role |
|-----------|------|
| **Gameplay systems** | Player movement, inventory and crafting, survival needs, tree felling, building, and saving and loading |
| **Audio** | Decoding and mixing of FMOD audio banks |
| **Asset inspector** | Separate command-line tool that examines and unpacks UnityFS bundles and serialized files, exports scene data as JSON, and extracts textures and meshes |
| **Development and modding** | Live code reloading, JSON-based mods, and Python-based integration tests |

The asset inspector draws on code ported from tools such as UnityPy, [[assetstudio|AssetStudio]], and AssetsTools.NET. (source: wiki/sources/descriptions/4cecoder__forest-blood.md)

## Scope and limits

The project is aimed at players and developers interested in game preservation, engine reimplementation, and studying Unity game formats. It requires assets from a user-owned copy of *The Forest*, and the README lists it as a work in progress. (source: wiki/sources/descriptions/4cecoder__forest-blood.md)

## Positioning

Listed under **Game Engine → Source**, Forest Blood is a replacement engine that reads the original game's data, like [[redsf]] and [[capgrasdelusion]]. Its inspector covers Unity 5.6 data for one title, while general-purpose extractors such as [[assetstudio]], [[asset-ripper]], and [[folio]] (Unity 2019+) target many games. See [[concepts/game-assets]].

## Links

- Repo: https://github.com/4cecoder/forest-blood

## Related

[[concepts/game-assets]] · [[assetstudio]] · [[asset-ripper]] · [[folio]] · [[redsf]] · [[capgrasdelusion]] · [[overviews/game-engine]]
