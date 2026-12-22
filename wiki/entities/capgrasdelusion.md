---
title: CapgrasDelusion
kind: entity
topics: [reverse-engineering, game-engine]
sources:
  - wiki/sources/descriptions/Martymoose98__CapgrasDelusion.md
updated: 2026-12-22
confidence: high
---

# CapgrasDelusion

**CapgrasDelusion** ([Martymoose98/CapgrasDelusion](https://github.com/Martymoose98/CapgrasDelusion)) is a C++ engine reconstruction of *NieR Replicant ver.1.22474487139*. It runs using a player's own copy of the game to boot into the main menu and support a free camera view of game levels. It serves as a comprehensive resource for game security researchers, reverse engineers, and engine preservationists. (source: wiki/sources/descriptions/Martymoose98__CapgrasDelusion.md)

## Engine Reconstruction

The project rebuilds the underlying proprietary game engine, recreating essential layers:
- **Graphics Layer:** Rebuilds the renderer to support rendering game levels and a free camera view.
- **User Interface:** Reconstructs the user interface rendering system for the main menu.
- **Middleware Integrations:** Incorporates standard engine middleware, including **Wwise** for sound and **Enlighten** for global illumination.

## File Utilities & Extraction

To facilitate reverse engineering and asset inspection, the project features specialized file utilities and Python scripts:
- **Archive Listing:** Lists the contents of different game archives.
- **Extraction & Verification:** Extracts and verifies different PACK containers and game textures.

## Links

- Repo: https://github.com/Martymoose98/CapgrasDelusion

## Related

[[overviews/reverse-engineering]] · [[overviews/game-engine]]
