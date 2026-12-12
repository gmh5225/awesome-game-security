---
title: Chaos AntiCheat
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/bobrykmv-lgtm__ChaosAntiCheat.md
updated: 2026-12-12
confidence: medium
---

# Chaos AntiCheat

**Chaos AntiCheat** (bobrykmv-lgtm/ChaosAntiCheat) is a modular and lightweight server-side anti-cheat plugin for Minecraft servers built on the Spigot/Paper API. Written in Java, it protects servers against common hack clients and modifications by blocking client mod signatures, verifying network packet/channel data, and analyzing suspicious player behaviors. It is designed to provide efficient, server-side security measures without high performance overhead. (source: wiki/sources/descriptions/bobrykmv-lgtm__ChaosAntiCheat.md)

## Core Capabilities

- **Combat and Movement Checks** — Features click speed checks, combat reach/angle checks, and illegal block-break validation to identify standard combat and mining hacks. (source: wiki/sources/descriptions/bobrykmv-lgtm__ChaosAntiCheat.md)
- **FreeCam & X-Ray Mitigation** — Deters FreeCam exploits using raycast interaction checks, and utilizes behavioral mining analysis to detect X-Ray users. (source: wiki/sources/descriptions/bobrykmv-lgtm__ChaosAntiCheat.md)
- **KillAura Detection** — Spawns invisible armor stand trap bots around players to detect and autoban KillAura cheaters. (source: wiki/sources/descriptions/bobrykmv-lgtm__ChaosAntiCheat.md)
- **Packet and Channel Verification** — Implements packet and custom channel checks to prevent exploitation of server-client communication channels and block specific client mod signatures. (source: wiki/sources/descriptions/bobrykmv-lgtm__ChaosAntiCheat.md)

## Links

- Repo: https://github.com/bobrykmv-lgtm/ChaosAntiCheat

## Related

[[overviews/anti-cheat]] · [[concepts/detector-operations]] · [[linga-anticheat-system]] · [[argus-ac]] · [[powerac]] · [[thorium-minecraft-plugin]]
