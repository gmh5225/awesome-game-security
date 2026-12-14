---
title: eqwire
kind: entity
topics: [game-network, game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/hammackj__eqwire.md
updated: 2026-12-14
confidence: high
---

# eqwire

A passive network traffic reader and analyzer for EverQuest and EverQuest Legends that extracts game data from network packets. Developed in Rust, it parses packets either live from a network interface or offline from packet capture files, storing the extracted information (items, recipes, tasks, NPC spawn locations) in a local SQLite database. It operates fully passively, reading incoming traffic without transmitting data back to the game server. It is primarily used for game database mining, reverse engineering, and protocol analysis. (source: wiki/sources/descriptions/hammackj__eqwire.md)

## Links

- Repo: https://github.com/hammackj/eqwire

## Related

[[overviews/game-network]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[packet-sniffer]]
