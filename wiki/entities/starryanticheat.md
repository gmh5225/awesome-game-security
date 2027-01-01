---
title: StarryAntiCheat
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/Happies123__StarryAntiCheat.md
updated: 2027-01-01
confidence: medium
---

# StarryAntiCheat

**StarryAntiCheat** ([Happies123/StarryAntiCheat](https://github.com/Happies123/StarryAntiCheat)) is a lightweight, **protocol-level** Minecraft anti-cheat plugin for **Spigot**, **Paper**, **Purpur**, and **Folia** servers. It is written in **Java 8**, depends on **PacketEvents** to inspect player packets without NMS reflection, and is designed to run **one JAR** across Minecraft **1.8.8 through 1.21+**. (source: wiki/sources/descriptions/Happies123__StarryAntiCheat.md)

The README lists it as a PacketEvents-based Minecraft server anti-cheat with combat, movement, packet, and world checks. (source: wiki/sources/descriptions/Happies123__StarryAntiCheat.md)

## Detection stack

The plugin provides **55 independently configurable checks** covering combat, movement, scaffold and block interaction, player actions, and packet abuse. Checks use **entity-history collision**, **delayed interpolation**, **knockback simulation**, and **physics-based movement prediction**. (source: wiki/sources/descriptions/Happies123__StarryAntiCheat.md)

This PacketEvents inspection lane sits beside other multi-version Minecraft packet anti-cheats such as [[simple-anti-cheat]], [[arrow-anticheat]], [[bs-anticheat]], and [[nopp-anticheat]].

## Staff operations

Server operators can **monitor alerts**, apply **setbacks with ground-safety checks**, and manage detections from an **in-game GUI**. Pair rollout with [[detector-operations]]: calibrate independently configurable checks and setback behavior before treating a hit as grounds for unattended enforcement. (source: wiki/sources/descriptions/Happies123__StarryAntiCheat.md)

## Links

- Repo: https://github.com/Happies123/StarryAntiCheat

## Related

[[overviews/anti-cheat]] · [[detector-operations]] · [[simple-anti-cheat]] · [[arrow-anticheat]] · [[bs-anticheat]] · [[nopp-anticheat]] · [[minecraft-anticheat-list]]
