---
title: Cairn
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/NaySurGithub__Cairn.md
updated: 2026-12-26
confidence: medium
---

# Cairn

Cairn is a lightweight, server-side anti-cheat plugin written in PHP for the Altay Minecraft Bedrock server software. It monitors player actions—including combat and movement inputs—to detect abnormalities such as KillAura, reach, hitboxes, speed hacking, flight, and air jumps without running full client simulation on every tick. The project leverages transaction queues, latency probes, and custom threshold configurations for alerts, setbacks, and kicks, while integrating comprehensive benchmarking tests to optimize performance. It is primarily designed for Minecraft Bedrock server administrators and developers seeking to secure their servers against client-side cheats and exploits while maintaining high server tick rates. (source: wiki/sources/descriptions/NaySurGithub__Cairn.md)

## Detection stack

- **Movement checks:** Speed hacking, flight, and air jumps.
- **Combat checks:** KillAura, reach, and hitboxes.
- **Architecture:** Employs transaction queues and latency probes to avoid the overhead of full client physics simulation on every tick, keeping server tick rates high.
- **Actions:** Customizable threshold configurations trigger alerts, coordinate setbacks, or initiate kicks.
- **Validation:** Integrates built-in benchmarking tests to optimize execution times and verify performance characteristics.

## Links

- Repo: https://github.com/NaySurGithub/Cairn

## Related

[[overviews/anti-cheat]] · [[concepts/detector-operations]] · [[amethyst]] · [[blarion-anticheat]] · [[bedrockguard]] · [[ghost-anticheat]] · [[levi-anticheat]]
