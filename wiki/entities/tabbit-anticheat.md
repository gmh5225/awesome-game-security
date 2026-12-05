---
title: TabbitAntiCheat
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/Usermanter__TabbitAntiCheat.md
updated: 2026-12-05
confidence: medium
---

# TabbitAntiCheat

**TabbitAntiCheat** (Usermanter/TabbitAntiCheat) is a **lightweight server-side anti-cheat plugin for Paper Minecraft 1.21.11**: Java with **JDK 21** and the Paper API, monitoring player movement, combat, and world interaction and kicking when configurable **violation levels** exceed thresholds. It ships roughly **fifteen behavioral checks**—fly, speed, reach, kill aura, **view-angle GCD** aim-assist heuristics, autoclicker CPS and timing consistency, x-ray mining ratios, scaffold, nuker, and chat spam—and identifies common hacked clients by matching reported **client brands** and **plugin message channel** names against signatures (e.g. Wurst, Meteor). Movement violations can trigger **rollback setbacks**; enforcement state stays **in-memory**. Operators use the **`/ac`** command suite for alerts, reload, logs, exemptions, and manual punishment. Aimed at server administrators who want a configurable heuristic layer rather than a commercial AC product. (source: wiki/sources/descriptions/Usermanter__TabbitAntiCheat.md)

## Links

- Repo: https://github.com/Usermanter/TabbitAntiCheat

## Related

[[overviews/anti-cheat]] · [[overviews/game-hacking]] · [[guardx]] · [[bs-anticheat]] · [[bastion]] · [[minecraft-anticheat-list]]