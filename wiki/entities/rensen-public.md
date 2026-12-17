---
title: Rensen Public
kind: entity
topics: [game-hacking]
sources:
  - wiki/sources/descriptions/Coslly__Rensen-Public.md
updated: 2026-12-17
confidence: high
---

# Rensen Public

**Rensen Public** (Coslly/Rensen-Public) is an open-source, multi-functional external game utility developed for **Counter-Strike 2 (CS2)**. Developed in **C++** for 64-bit Windows, the tool operates strictly through external, read-only memory operations (RPM) to scan process data without modifying memory directly, minimizing direct injection telemetry. (source: wiki/sources/descriptions/Coslly__Rensen-Public.md)

## Key Features

- **External overlay menu** — built using EasyGUI to render menus and options over the game window.
- **ESP rendering** — projects 3D world-space coordinates onto 2D screen coordinates using [[world-to-screen]] view matrix transformations.
- **Smooth aim assisting** — targets enemies through simulated mouse events rather than directly writing to the game's view angles.
- **Automated triggers & utilities** — supports automated action triggering, along with custom map pathing and waypoint navigation for game automation.

The project serves as an educational reference for game security researchers, reverse engineers, and developers studying memory manipulation, external overlay rendering, and safe automation techniques.

## Links

- Repo: https://github.com/Coslly/Rensen-Public [An external cheat menu for Counter-Strike 2 (CS2) built with EasyGUI, featuring ESP and aimbot.]

## Related

[[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[world-to-screen]]
