---
title: GPTK Patcher Tool
kind: entity
topics: [graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/macprotips__GPTK-Patcher-Tool.md
updated: 2026-12-07
confidence: medium
---

# GPTK Patcher Tool

**GPTK Patcher Tool** is a macOS application (Swift + SwiftUI, optional CLI) that patches **CrossOver** and **NotProton** installs by swapping bundled graphics and compatibility components for newer user-supplied builds. It orchestrates replacements for Apple’s **Game Porting Toolkit**, **DXMT**, **DXVK**, custom **MoltenVK** builds, and the **KosmicKrisp** Vulkan loader while keeping originals as rollback backups. The patch engine handles disk images, signing and launch repair, per-bottle environment variables, Steam launch-option updates, and **DLSS→MetalFX** routing for Windows games on Apple Silicon. It targets Mac gamers and researchers who need controlled, reversible modification of Wine-based runners when stock CrossOver translation layers are insufficient for DirectX and Vulkan titles. (source: wiki/sources/descriptions/macprotips__GPTK-Patcher-Tool.md)

Sits in the macOS **Wine / CrossOver graphics-stack** lane beside runtime AC-focused tools such as [[crossover-patcher]] and launcher workflows such as [[obelisk]], but focuses on user-supplied DX/Vulkan→Metal component upgrades rather than anti-cheat-specific binary patches.

## Links

- Repo: https://github.com/macprotips/GPTK-Patcher-Tool

## Related

[[crossover-patcher]] · [[macshade]] · [[x64-mac-recomp]] · [[apple-silicon-port-factory]] · [[obelisk]] · [[mac-game-library-advisor]] · [[overviews/graphics-api]] · [[overviews/game-hacking]]