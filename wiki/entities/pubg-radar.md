---
title: PUBG Radar
kind: entity
topics: [game-hacking, graphics-api, reverse-engineering]
sources:
  - wiki/sources/descriptions/TwilightMaharaja__PUBG-Radar.md
updated: 2026-11-29
confidence: medium
---

# PUBG Radar

**PUBG Radar** (TwilightMaharaja/PUBG-Radar) is a Windows **external** companion for PlayerUnknown's Battlegrounds that reads **PUBG process memory** from a separate **user-mode** C++20 program and renders a live **2D minimap** with optional lightweight ESP. The UI uses a **DirectX 11 Dear ImGui** overlay. Features include player and vehicle blips, airdrop and zone markers, configurable zoom and rotation, **stream-proof** display mode, saved configuration, and a **panic unload** hotkey. The design stresses a **minimal detection footprint**: no injection into the game process, no kernel driver, no aim assistance, and no in-process hooks—radar and tactical state presentation only. Intended for game security researchers, reverse engineers, and anti-cheat analysts studying **external memory reading**, **overlay techniques**, and how companion tools surface tactical game state outside the client. (source: wiki/sources/descriptions/TwilightMaharaja__PUBG-Radar.md)

Contrasts with kernel-assisted PUBG externals such as [[valthrun-pubg]] (Zenith driver + input injection) and full ESP stacks such as [[pubg-dx]] or [[pubg-public]]; sits beside [[d3d11-overlay-imgui]], [[pubg-lite-esp]], and [[pubg-demo]] in the external DXGI / layered-overlay lane.

## Architecture highlights

| Component | Role |
|-----------|------|
| Cross-process reads | OpenProcess-style user-mode memory access (no inject) |
| Rendering | DX11 + ImGui 2D minimap overlay |
| Features | Player/vehicle/airdrop/zone blips; optional light ESP |
| UX | Zoom, rotation, stream-proof mode, saved config, panic unload |
| Threat model | External-only; radar-focused vs full cheat modules |

## Links

- Repo: https://github.com/TwilightMaharaja/PUBG-Radar

## Related

[[pubg-external-cheat]] · [[valthrun-pubg]] · [[pubg-demo]] · [[d3d11-overlay-imgui]] · [[anti-screenshot-capture]] · [[battleye]] · [[overviews/game-hacking]] · [[overviews/graphics-api]]