---
title: Kerosene Cheat Deck
kind: entity
topics: [game-hacking, cheat]
sources:
  - wiki/sources/descriptions/Maxello1__kerosene-cheat-deck.md
updated: 2026-12-19
confidence: high
---

# Kerosene Cheat Deck

[[kerosene-cheat-deck]] (developed by Maxello1) is an open-source `.asi` plugin and add-on for the Kerosene SDK, designed to unlock, browse, and automate all sixty-one standard story-mode cheats in *Grand Theft Auto VI* (offline story mode).

## Key Features

*   **One-Click Menu Unlocks:** Instantly unlocks the built-in story-mode cheat menu and all 61 standard cheats in a single action without altering actual challenge progress.
*   **Signature Resolution:** Built using C++17, the plugin resolves memory signature offsets to dynamically locate and modify the running game's unlock bits.
*   **Automated Phone Inputs:** Simulates and automates directional phone inputs using [[entities/vicehook | ViceHook]] API calls, enabling seamless cheat activation.
*   **Cheat Search Engine:** Features a full-fledged search engine to easily browse and locate specific cheats from the sixty-one standard options.
*   **Dynamic Input Simulation:** Compensates for varying frame rates to ensure input simulation remains reliable and consistent.
*   **Simulation Test Suite:** Includes an offline simulation test suite to validate menu state transitions and inputs before deploying in-game.

## Context and Ecosystem

Cheat Deck operates as an ASI plugin designed for GTA VI reverse engineers, modders, and players wanting to bypass progression gates in offline story mode. It integrates with Kerosene (utilizing Kerosene SDK) and requires [[entities/vicehook | ViceHook]] to automate the in-game phone inputs.

(source: wiki/sources/descriptions/Maxello1__kerosene-cheat-deck.md)
