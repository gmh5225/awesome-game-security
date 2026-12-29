---
title: Folio
kind: entity
topics: [game-engine, reverse-engineering]
sources:
  - wiki/sources/descriptions/tonewright__folio.md
updated: 2026-12-29
confidence: medium
---

# Folio

Read-only desktop asset browser and extractor for Windows and Linux. It opens the archives of Unreal Engine 4/5 and Unity 2019+ games so their contents can be inspected and exported. Built with Tauri: a Rust backend reads and converts archives, and a React/JavaScript interface is designed to stay responsive with hundreds of thousands of files. (source: wiki/sources/descriptions/tonewright__folio.md)

## Capabilities

| Area | Detail |
|------|--------|
| Browse | File search and thumbnails; comparison of patched files with their earlier versions |
| Preview | Textures, 3D models, animations, materials, data tables, properties, and raw hex |
| Extract | Original files, or converted PNG, DDS, GLB, and JSON |
| User-supplied inputs | AES keys, `.usmap` property mappings, Unity scramble tables, and Unity type layouts |
| Plugins | Sandboxed JavaScript, such as a plugin that shows the hashes mods use to identify textures and models |

(source: wiki/sources/descriptions/tonewright__folio.md)

## Research context

Mainly useful for game modding, asset research, and reverse engineering of game file formats. (source: wiki/sources/descriptions/tonewright__folio.md)

- Folio refuses to read a game's files while that game is running, so it is an offline archive reader and not a live-process tool. (source: wiki/sources/descriptions/tonewright__folio.md)
- The source describes keys, mappings, and scramble tables as supplied by the user. It does not say that Folio recovers them. [[universal-asset-ripper]], by contrast, scans for AES keys by entropy.
- A failed or partial preview can come from a wrong key, mapping, or type layout. It is not evidence of file corruption or tampering by itself (inference; see [[engine-artifact-selection]]).

## Links

- Repo: https://github.com/tonewright/folio

## Related

[[paksmith]] · [[uassetgui]] · [[uassetapi]] · [[asset-ripper]] · [[assetstudio]] · [[universal-asset-ripper]] · [[concepts/game-assets]] · [[overviews/game-engine]]
