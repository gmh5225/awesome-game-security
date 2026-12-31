---
title: WardlyAC
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/va1dy__WardlyAC.md
updated: 2026-12-31
confidence: medium
---

# WardlyAC

**WardlyAC** ([va1dy/WardlyAC](https://github.com/va1dy/WardlyAC)) is a **cloud machine-learning PvP anti-cheat plugin** for **Minecraft 1.17 through 1.21.11** servers running **Java 17 to 25**. It targets **Paper** and **Folia** operators who want combat-cheat detection with low tick-thread impact. The plugin records combat telemetry and sends it to a **remote model** to detect **Smooth KillAura**, **AimAssist**, and **SnapAura**. (source: wiki/sources/descriptions/va1dy__WardlyAC.md)

## Editions

Operators can choose one of two JARs:

- **Standalone ML JAR** — a second PvP layer beside an existing anti-cheat, without GrimAC classes.
- **Full JAR** — the same ML layer plus **GrimAC** simulation checks and operator tools such as tags and fake players.

The project is built primarily in **Java** on **GrimAC** and **PacketEvents**, with **Kotlin** Gradle scripts. (source: wiki/sources/descriptions/va1dy__WardlyAC.md)

## Staff operations

Staff commands cover **license binding**, **model selection**, **ML alerts**, a **combat-probability inspect GUI**, and **optional telemetry**. That review surface sits next to other hosted-ML Minecraft combat plugins such as [[foxac]], [[mkac]], [[shard]], and [[eigen-anticheat]], and next to the GrimAC movement-simulation stack in [[grim]]. Pair with [[ai-aimbot-detection]] for the server-side ML combat lane and with [[detector-operations]] when turning an ML score into staff action. (source: wiki/sources/descriptions/va1dy__WardlyAC.md)

## Links

- Repo: https://github.com/va1dy/WardlyAC

## Related

[[overviews/anti-cheat]] · [[ai-aimbot-detection]] · [[detector-operations]] · [[grim]] · [[foxac]] · [[mkac]] · [[shard]] · [[eigen-anticheat]] · [[powerac]]
