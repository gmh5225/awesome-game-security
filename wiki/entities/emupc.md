---
title: EmuPC
kind: entity
topics: [mobile-security, emulation, graphics-api]
sources:
  - wiki/sources/descriptions/yabdelsa2862-lab__EmuPC.md
updated: 2026-12-13
confidence: high
---

# EmuPC

An advanced x86/x64 Windows game compatibility layer and emulator designed to run PC games on iOS and iPadOS devices. Developed in C, C++, and Swift, the project allows DirectX 9–12 Windows games to run via Metal without requiring a jailbreak.

## Core Features

- **Translation & Emulation:** Integrates JIT translation powered by **FEX-Emu** alongside a custom **Wine**-based translation layer.
- **Graphics Translation:** Leverages Apple's **Metal Shader Converter** to translate DirectX 9–12 graphics calls into Metal rendering APIs.
- **Mod & Platform Integration:** Provides built-in mod management supporting **Thunderstore** and **Steam Workshop**.
- **User Interface & Input:** Features robust gamepad support, custom touch-control mapping, and an optimization engine designed to manage memory constraints on iOS/iPadOS mobile platforms.

EmuPC serves as a comprehensive environment for game compatibility research, reverse engineering, and running desktop-class Windows games directly on Apple mobile ecosystems. (source: wiki/sources/descriptions/yabdelsa2862-lab__EmuPC.md)

## Links

- Repo: https://github.com/yabdelsa2862-lab/EmuPC

## Related

[[overviews/mobile-security]] · [[overviews/emulation]] · [[concepts/compatibility-layer]] · [[s2arm]] · [[bridgeboost]]
