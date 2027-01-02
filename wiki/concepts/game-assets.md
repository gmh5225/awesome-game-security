---
title: Game Assets
kind: concept
topics: [game-development, graphics-api]
sources:
  - wiki/sources/README-categories.md
  - wiki/sources/descriptions/laurentvv__universal-asset-ripper.md
  - wiki/sources/descriptions/tonewright__folio.md
  - wiki/sources/descriptions/4cecoder__forest-blood.md
  - wiki/sources/descriptions/raistlen007__OpenAFU.md
updated: 2027-01-02
confidence: medium
---

Game assets are the raw content used to create a game, including models, textures, audio, animations, and levels. Managing and protecting these assets is a key aspect of game development and security. Attackers may attempt to extract, modify, or inject custom assets for various purposes, including modding, cheating, or intellectual property theft.

## Key Aspects
*   **Asset Creation:** Tools and workflows for generating game content (e.g., 3D modeling software, image editors, sound studios).
*   **Asset Management:** Systems for organizing, versioning, and deploying assets within a game project.
*   **Asset Formats:** Various file formats used to store different types of game assets (e.g., glTF for 3D models, PNG/JPG for textures).
*   **Asset Protection:** Techniques to prevent unauthorized access, modification, or redistribution of game assets.

## Relevant Tools and Concepts
*   `Retro3DGraphicsCollection`: A collection of retro 3D graphics.
*   `retro-game-console-icons`: Retro game console icons.
*   `sprite-sheet-creator`: AI 2D pixel-art sprite sheets & parallax backgrounds.
*   `sprite-gen`: Codex/Claude skill for generating 2D game sprites and animation atlases.
*   `GOWTool`: A tool for God of War 2018.
*   `glTF`: Runtime 3D Asset Delivery format.
*   `tinygltf`: Header-only C++11 tiny glTF 2.0 library.
*   `3d-asset-factory`: CLI-first YAML to 3D asset pipeline.
*   `UAssetGUI`: Viewing and modifying UE4 game assets.
*   `UETools`: Accessing, reading and deserializing UE4 assets.
*   `UAssetAPI`: Low-level .NET library for reading and writing Unreal Engine game assets.
*   `paksmith`: Rust cross-platform Unreal Engine pak/UAsset explorer and extractor.
*   [[entities/universal-asset-ripper]]: Multi-engine extractor (Godot, Unreal, Unity, Windows PE) with MCP-backed inspection. (source: wiki/sources/descriptions/laurentvv__universal-asset-ripper.md)
*   [[entities/folio]]: Read-only Rust/Tauri GUI to browse, preview, and extract Unreal Engine 4/5 and Unity 2019+ assets, using user-supplied AES keys and `.usmap` mappings; it also compares patched files with earlier versions and will not read a game's files while that game is running. (source: wiki/sources/descriptions/tonewright__folio.md)
*   [[entities/forest-blood]]: Engine reimplementation for *The Forest* that loads Unity 5.6 assets and FMOD audio banks from an owned copy; its command-line inspector unpacks UnityFS bundles and serialized files and extracts textures and meshes. (source: wiki/sources/descriptions/4cecoder__forest-blood.md)
*   [[entities/openafu]]: Engine reimplementation for *Star Trek: The Next Generation - A Final Unity* that reads original data from disk or a CD image and documents the game's file formats and scripting. (source: wiki/sources/descriptions/raistlen007__OpenAFU.md)

The README Game Assets section lists **14** links as of 2026-12-29. (source: wiki/sources/README-categories.md)
