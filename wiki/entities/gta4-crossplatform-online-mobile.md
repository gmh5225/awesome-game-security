---
title: GTA IV Cross-Platform Online Mobile
kind: entity
topics: [reverse-engineering, graphics-api, game-engine]
sources:
  - wiki/sources/descriptions/Carlitack__gta4-crossplatform-online-mobile.md
updated: 2027-01-02
confidence: medium
---

# GTA IV Cross-Platform Online Mobile

**gta4-crossplatform-online-mobile** (Carlitack/gta4-crossplatform-online-mobile) is an unofficial fan project that statically recompiles the Xbox 360 version of *Grand Theft Auto IV* to run natively on iPhone, iPad, Android, and PC. It is built mainly in C++ on top of reliberty and supports cross-platform play in the game's original multiplayer. (source: wiki/sources/descriptions/Carlitack__gta4-crossplatform-online-mobile.md)

## Stack

| Component | Role |
|-----------|------|
| **XenonRecomp** | Translates PowerPC code into C++ |
| **XenosRecomp** | Converts shaders |
| **plume** | Rendering layer for Metal and Vulkan |
| **SDL** | Input |
| **[[imgui|Dear ImGui]]** | Menus |
| **FFmpeg** | Audio decoding |

(source: wiki/sources/descriptions/Carlitack__gta4-crossplatform-online-mobile.md)

## Runtime and multiplayer

The runtime reimplements Xbox 360 kernel and Xbox Live services. Players connect through a UDP relay that runs either inside one player's app or as a self-hosted Python server. (source: wiki/sources/descriptions/Carlitack__gta4-crossplatform-online-mobile.md)

## Features

- Customizable touch and motion controls, plus controller support
- Adaptive graphics quality and MetalFX upscaling
- Save backups
- In-game mod menu

(source: wiki/sources/descriptions/Carlitack__gta4-crossplatform-online-mobile.md)

## Scope and limits

Users must supply their own Xbox 360 game files and build the app themselves. The included engine notes and debugging documentation also serve developers studying game reverse engineering and console porting. (source: wiki/sources/descriptions/Carlitack__gta4-crossplatform-online-mobile.md)

## Positioning

Listed under **Xbox**, the project uses the same XenonRecomp and XenosRecomp toolchain as [[dead-rising-2-case-zero-xenon-recomp]], alongside other Xbox 360 recompilations such as [[mcla-pc]] and the ReXGlue-based [[any360]]. [[hunter-redeemer-recomp]] similarly pairs a mobile target with cross-platform multiplayer for an original Xbox game, and [[blur-recomp]] brings a Windows game to iOS and Android through Metal and Vulkan. For other *GTA IV* work, see [[liberty-flux]], [[gta4-rtx]], and [[gtaiv-eflc-fusionfix]].

## Links

- Repo: https://github.com/Carlitack/gta4-crossplatform-online-mobile

## Related

[[concepts/xbox]] · [[concepts/compatibility-layer]] · [[dead-rising-2-case-zero-xenon-recomp]] · [[mcla-pc]] · [[any360]] · [[xenia]] · [[hunter-redeemer-recomp]] · [[blur-recomp]] · [[liberty-flux]] · [[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
