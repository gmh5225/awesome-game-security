---
title: Valkyr
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/kwy404__valkyr.md
  - wiki/sources/README-categories.md
updated: 2026-12-04
confidence: medium
---

# Valkyr

**Valkyr** ([kwy404/valkyr](https://github.com/kwy404/valkyr)) is an open-source, **server-authoritative** anti-cheat platform for multiplayer games, implemented primarily in **Rust**. Authoritative game servers stream match events—movement, combat, economy actions—to a dedicated service that runs **explainable detectors** for physics abuse, combat anomalies, aim assistance, network tampering, and economy invariants, then fuses hits in a **Bayesian trust ledger** with configurable enforcement policies. The stack exposes an **HTTP JSON API** with moderation tooling, community review, signed webhooks, and optional client heartbeat integrity checks. SDK bindings cover **C, C++, C#, and Godot**, with server-side bridges for titles such as Counter-Strike 2, Minecraft, Rust, and Garry's Mod. The default deployment is **user-mode and privacy-oriented** without kernel drivers; optional client and kernel protection tiers live in the separate **valkyr-guard** component. Aimed at game operators, indie studios, and community server administrators who want a transparent, self-hostable alternative to closed commercial AC. (source: wiki/sources/descriptions/kwy404__valkyr.md)

## Architecture

| Layer | Role |
|-------|------|
| **Game server bridge** | Streams authoritative match events to the AC service |
| **Detection service** | Modular explainable detectors + Bayesian trust ledger + policy engine |
| **Control plane** | HTTP JSON API, moderation, community review, signed webhooks |
| **Optional client** | Heartbeat integrity checks; extended tiers via valkyr-guard |

## Links

- Repo: https://github.com/kwy404/valkyr

## Related

[[overviews/anti-cheat]] · [[concepts/detector-operations]] · [[concepts/ai-aimbot-detection]] · [[certael]] · [[guard-game]] · [[strictly]] · [[plugify-cs2ac]]