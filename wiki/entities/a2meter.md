---
title: a2meter
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/JamesLunaa__a2meter.md
updated: 2026-12-06
confidence: medium
---

# a2meter

**a2meter** (JamesLunaa/a2meter) is a passive **Aion 2** combat meter for **Windows** that derives fight statistics from captured and decoded game **network traffic**—without reading process memory or injecting into the client. It surfaces live DPS, healing, hit-type rates, party damage shares, deaths, buffs, and per-target breakdowns; persists fight history locally in **SQLite**; and offers an optional transparent click-through overlay plus a console companion. (source: wiki/sources/descriptions/JamesLunaa__a2meter.md)

The stack is **Rust** for **Npcap** packet capture, TCP reassembly, LZ4-framed protocol decoders, and a combat engine, packaged as a **Tauri 2** desktop app with a **Vue 3** frontend, alongside **Python** tooling for offline protocol analysis and PCAP replay. README lists passive Aion 2 combat metering with documented traffic format (cheat / networking lane). (source: wiki/sources/descriptions/JamesLunaa__a2meter.md)

## Design notes

- **Read-only client boundary:** analytics come from wire observables, not DLL hooks or memory scans—useful for private on-machine stats and for validating MMO combat messages against captures.
- **Research angle:** documented protocol format + PCAP replay supports reproducible MMORPG traffic RE without mutating game state.

## Links

- Repo: https://github.com/JamesLunaa/a2meter

## Related

[[npcap]] · [[quest-keeper]] · [[lost-ark-logger]] · [[packet-sniffer]] · [[hacking-online-games]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]]