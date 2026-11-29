---
title: Server-Authoritive Anti-cheat Architecture
kind: entity
topics: [anti-cheat, game-engine, game-hacking]
sources:
  - wiki/sources/descriptions/Sayplys__Server-Authoritive-Anti-cheat-Architecture.md
updated: 2026-11-29
confidence: medium
---

# Server-Authoritive Anti-cheat Architecture

**Server-Authoritive Anti-cheat Architecture** (Sayplys) is an experimental **FPS anti-cheat testbed** that measures whether a strictly authoritative game server with a **Fog of War (FoW)** visibility filter can mitigate cinematic cheats and wallhack-style **ESP** without relying on client-side detection alone. It targets game security engineers, anti-cheat researchers, and academics who want a reproducible platform for server-side defense studies. (source: wiki/sources/descriptions/Sayplys__Server-Authoritive-Anti-cheat-Architecture.md)

## Stack

- **Go authoritative server (64 Hz)** — delta snapshots, input buffering, and **per-client FoW filtering** so occluded opponent state never ships to clients that should not see it.
- **Unity 6 C# client** — plays against the authoritative simulation over a custom binary **UDP** protocol.
- **Headless Go agents** — replay deterministic traces and inject attacks for controlled adversarial campaigns.
- **Python oracles** — independent **integrity** and **confidentiality** checks on whether hidden state leaked to clients or traces.

## Benchmarking

Deterministic trace campaigns, **Docker**-based runs with **netem** or userspace **netemu**, **PCAP** analysis, and **memory-scan** probes quantify leaks of occluded opponent information—framed as measurable ESP/confidentiality failure rather than anecdotal “feels like wallhack” reports.

## Positioning

Complements telemetry-review labs such as [[apex-anticheat-lab]] and behavioural FPS stacks such as [[aegis-ac-fps]] with a **netcode + visibility** experiment: authoritative replication boundaries and FoW as the primary ESP containment layer, evaluated with scripted attackers and oracles instead of production ban pipelines.

## Links

- Repo: https://github.com/Sayplys/Server-Authoritive-Anti-cheat-Architecture

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[ultimo]] · [[larping-anti-cheat]] · [[guard-game]] · [[lightyear]] · [[detect-fps-hackers]] · [[apex-anticheat-lab]] · [[engine-trust-boundaries]]