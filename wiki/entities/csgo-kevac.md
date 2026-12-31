---
title: CSGO-KevAC
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/banyourself__CSGO-KevAC.md
updated: 2026-12-31
confidence: medium
---

# CSGO-KevAC

**KevAC** ([banyourself/CSGO-KevAC](https://github.com/banyourself/CSGO-KevAC)) is a **server-side anti-cheat plugin** for **Counter-Strike: Global Offensive** dedicated servers. It runs on **SourceMod** and is written in **SourcePawn**. It sits in the same server-authoritative Source 1 lane as [[little-anti-cheat]], [[nocheatz-3]], and [[sm-plugin-antibhopcheat]]. (source: wiki/sources/descriptions/banyourself__CSGO-KevAC.md)

## Detection surface

The summary lists about **forty-five detectors** covering:

- **Listener DLLs**, observed through a companion engine extension.
- **Cheat-protected convars**.
- **Netcode anomalies**.
- **Movement and aim heuristics**, including bunny-hop, strafe, and trigger patterns.

(source: wiki/sources/descriptions/banyourself__CSGO-KevAC.md)

The documented limit is that **purely visual memory cheats** cannot be caught from the dedicated server. Pair this page with [[detector-operations]] when turning a detector hit into an enforcement decision, and with [[ai-aimbot-detection]] for aim-side heuristics. (source: wiki/sources/descriptions/banyourself__CSGO-KevAC.md)

## Enforcement and review

Each check has its own action: **log**, **kick**, **SourceMod ban**, or optional **SourceBans++**. Operators can hold hits in a **reviewable ban queue** that captures the **pre-ban command stream**, and they can **whitelist** players per detector. That review-first path keeps collector evidence separate from an automatic sanction. (source: wiki/sources/descriptions/banyourself__CSGO-KevAC.md)

## Research use

KevAC is aimed at CS:GO server operators who want behavioral and packet-level detection on dedicated servers without a client install. (source: wiki/sources/descriptions/banyourself__CSGO-KevAC.md)

## Links

- Repo: https://github.com/banyourself/CSGO-KevAC

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[detector-operations]] · [[ai-aimbot-detection]] · [[little-anti-cheat]] · [[nocheatz-3]] · [[sm-plugin-antibhopcheat]] · [[csgo-ac]] · [[source-engine]]
