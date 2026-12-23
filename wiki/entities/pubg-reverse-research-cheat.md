---
title: pubg-reverse-research-cheat
kind: entity
topics: [game-hacking, reverse-engineering, dma-attack, graphics-api]
sources:
  - wiki/sources/descriptions/AIN-sch__pubg-reverse-research-cheat.md
updated: 2026-12-23
confidence: high
---

# pubg-reverse-research-cheat

A PlayerUnknown's Battlegrounds (PUBG) read-only game data extraction and visual overlay tool utilizing **Direct Memory Access (DMA)** (AIN-sch). Written primarily in **C++20**, the project serves as an educational reference for low-level memory interactions, game-offset relocation, and anti-cheat bypass techniques. (source: wiki/sources/descriptions/AIN-sch__pubg-reverse-research-cheat.md)

## Key Technical Features

- **Direct Memory Access:** Bypasses standard OS process-memory APIs and active anti-cheat process scans by performing hardware-level physical memory reads from a separate host. (source: wiki/sources/descriptions/AIN-sch__pubg-reverse-research-cheat.md)
- **Advanced Memory Extraction:** Employs performance-optimized memory acquisition techniques including **scatter reading** and **TLB cache management** to minimize latency and memory bus load.
- **Obfuscated Pointer Decryption:** Implements dynamic decryption engines capable of decoding complex and obfuscated memory pointers on the fly.
- **ImGui Visual Interface:** Features interactive menus and visual overlays built on **ImGui**, **DirectX 11**, and system-native **Win32**.
- **Offset Self-Relocation:** Includes comprehensive offset self-relocation guidelines and a self-testing framework to easily maintain functionality and survive client/game version updates.

## Links

- Repo: https://github.com/AIN-sch/pubg-reverse-research-cheat

## Related

[[concepts/dma]] · [[dma-attacks]] · [[pubg-dumper]] · [[pubg-dump-offset]] · [[pubg-p2c-re]] · [[pubg-external-cheat]] · [[pubg-internal]] · [[valthrun-pubg]] · [[unreal-object-model]] · [[overviews/game-hacking]] · [[overviews/dma-attack]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
