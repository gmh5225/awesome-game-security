---
title: AntiHide
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/csgo228cheese-blip__AntiHide.md
updated: 2026-12-19
confidence: high
---

# AntiHide

**AntiHide** is an open-source, server-side Minecraft plugin designed to detect client-side mods and translation filters without requiring any client-side installations. Developed in **Java** for **Paper 1.21.11** servers, it focuses on analyzing client translation keys and validating device-level fingerprints to enforce fair play. (source: wiki/sources/descriptions/csgo228cheese-blip__AntiHide.md)

## Core Capabilities

- **Client Mod & Filter Detection** — Detects client-side modifications and translation-filter exploits without client-side modifications by checking language and keybind tables via silent queries.
- **Advanced Query Probes** — Utilizes phantom sign probes, virtual anvil fallbacks, and a silent, extraction-protected resource pack to query client translation keys.
- **Device Fingerprinting** — Features a cache-fingerprint device service to track client device IDs.
- **Ecosystem Integration** — Integrates with **EssentialsX** for hardware-level ban enforcement, and natively supports anti-cheat integration with **GrimAC** (and its extended forks like [[csgo228cheese-blip-anticheat]]).

## Links

- Repo: https://github.com/csgo228cheese-blip/AntiHide

## Related

[[csgo228cheese-blip-anticheat]] · [[grim]] · [[detector-operations]] · [[overviews/anti-cheat]]
