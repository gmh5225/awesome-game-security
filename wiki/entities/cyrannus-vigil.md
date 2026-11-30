---
title: Cyrannus Vigil (Vigil)
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/Myrhex-x__cyrannus-vigil.md
updated: 2026-11-30
confidence: medium
---

# Cyrannus Vigil (Vigil)

**Vigil** (Myrhex-x/cyrannus-vigil) is a **server-authoritative anti-cheat framework** for **Roblox**, written in **Luau**. Validation uses only what the server can observe—player behavior is checked without trusting client-reported cheat signals. Developed alongside a roleplay title but packaged for any experience that wants practical, low-overhead server-side mitigation instead of client-only heuristics. (source: wiki/sources/descriptions/Myrhex-x__cyrannus-vigil.md)

## Detection surface

Modular server-side detectors cover movement anomalies (speed, teleport, noclip, fly, integrity), **RemoteEvent** abuse (floods, malformed payloads, honeypot decoy remotes), prompts and clicks, combat legitimacy, prop ownership, and a lightweight **client pulse tripwire**. (source: wiki/sources/descriptions/Myrhex-x__cyrannus-vigil.md)

## Enforcement

**Decaying violation scores** drive enforcement: lag-aware movement setbacks, staff alerts, kicks, and a repeat-offense ban ladder. Integrates with official **Roblox ban APIs**, with local records as fallback. Ships with tests. (source: wiki/sources/descriptions/Myrhex-x__cyrannus-vigil.md)

## Audience

Roblox developers needing a modular Luau AC with broad movement/remote/combat coverage and graduated enforcement—alongside frameworks such as [[acf]], staff pipelines such as [[anticheat-dashboard]], and remote hardening such as [[cheeto]].

## Links

- Repo: https://github.com/myrhex-x/cyrannus-vigil

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[acf]] · [[volcano-ac]] · [[anticheat-dashboard]] · [[cheeto]] · [[headcraft-roblox-connection]] · [[detector-operations]] · [[roblox-speed-tester]]