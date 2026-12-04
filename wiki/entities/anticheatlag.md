---
title: AntiCheatLag
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/AnNgTv__AntiCheatLag.md
  - wiki/sources/README-categories.md
updated: 2026-12-04
confidence: medium
---

# AntiCheatLag

**AntiCheatLag** (AnNgTv/AntiCheatLag) is a **detection-only** Paper **1.20.6** server plugin (Java 21; Maven) that monitors **horizontal player movement** and alerts staff when speed exceeds configurable thresholds over **rolling time windows**. It accumulates distance per window, tracks **consecutive suspicious samples**, and notifies online moderators—without teleporting players, canceling actions, or inducing artificial lag. Administrators reload settings and inspect per-player samples via in-game commands; permissions cover bypass, notification, and administration. README category: Anti Cheat / game:minecraft. (source: wiki/sources/descriptions/AnNgTv__AntiCheatLag.md)

## Detection stack

- **Horizontal movement sampling** — distance accumulated per rolling window against configurable speed limits.
- **Consecutive-hit gating** — repeated suspicious windows before staff notification to reduce one-off spikes.
- **No punitive server actions** — alerts only; contrasts with setback/rubber-band or fake-lag deterrent plugins.

## Staff / operations

Reloadable configuration, per-player sample inspection commands, and permission-separated bypass vs notify vs admin roles suit operators who want a **lightweight speed-hack anomaly detector** for research and moderation on Paper hosts.

## Positioning

Narrow **movement-speed** scope beside broader Bukkit-event plugins such as [[bloon-anti-cheat]] and [[void-anticheat]], and contrasts with full modular Paper stacks ([[h-ac]], [[bs-anticheat]]) that layer combat, packet, and punishment ladders. Aligns with **human-review-first** detector-ops patterns documented in [[detector-operations]].

## Links

- Repo: https://github.com/AnNgTv/AntiCheatLag

## Related

[[bloon-anti-cheat]] · [[void-anticheat]] · [[detector-operations]] · [[overviews/anti-cheat]]