---
title: AzyreDll
kind: entity
topics: [game-hacking, graphics-api]
sources:
  - wiki/sources/descriptions/AnarchDevelopment__AzyreDll.md
updated: 2026-12-24
confidence: medium
---

# AzyreDll

**AzyreDll** (AnarchDevelopment/AzyreDll) is an internal custom client and cheat SDK designed for Minecraft Bedrock Edition running on Windows 10/11 with DirectX 11. The project features a comprehensive suite of gameplay modules including combat enhancements like KillAura, movement utilities like Scaffold, visual modifications like ESP and custom animations, and an integrated chat system. It utilizes advanced reverse-engineering techniques, memory patching, and vtable hooking via MinHook, employing ImGui for UI rendering and Luau for scripting. The project serves as a practical resource for game security research, anti-cheat analysis, and client-side game modification within UWP and DirectX 11 environments. (source: wiki/sources/descriptions/AnarchDevelopment__AzyreDll.md)

## Architecture

- **Hooking** — Utilizing MinHook for virtual table (vtable) hooking and advanced memory patching in UWP (Universal Windows Platform) environments.
- **Overlay** — Immediate-mode Dear ImGui overlay utilizing DirectX 11 on Windows 10/11.
- **Scripting Engine** — Integrated Luau scripting engine enabling modular custom modules and dynamic run-time script execution.
- **Feature Modules** — Multi-category gameplay suite spanning combat modules (KillAura), movement (Scaffold), visuals (ESP, custom animations), and custom chat messaging.

## Links

- Repo: https://github.com/AnarchDevelopment/AzyreDll

## Related

[[aegledll]] · [[entities/horizon]] · [[present-hook]] · [[ntminhook]] · [[imgui]] · [[overviews/game-hacking]] · [[overviews/graphics-api]]
