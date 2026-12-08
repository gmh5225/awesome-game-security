---
title: Bills Must Be Paid Save Editor
kind: entity
topics: [game-hacking, reverse-engineering, game-engine]
sources:
  - wiki/sources/descriptions/mubix__bills_must_be_paid_editor.md
updated: 2026-12-08
confidence: medium
---

# Bills Must Be Paid Save Editor

Unofficial local save editor for the Windows Steam version of *Bills Must Be Paid* (mubix/bills_must_be_paid_editor). Go binary serves a loopback HTTP browser UI so players inspect and modify campaign progress without running the game. The tool auto-discovers Steam `LocalLow` save slots, documents reverse-engineered Unity UTF-8 JSON save format version 5, and applies **byte-preserving** splices on approved fields instead of re-encoding the entire file. Bounded edits cover balances, upgrades, cards, coins, prestige items, gadgets, pigs, and hammers with prerequisite checks; verified off-disk backups are required before writes via Windows replace APIs—useful for studying offline persistence, unsigned/unencrypted client save data, and safe file-replacement workflows. (source: wiki/sources/descriptions/mubix__bills_must_be_paid_editor.md)

## Usage notes

- Loopback-only UI; no injection—trust boundary is the save file on disk.
- Byte-preserving field splices and mandatory backups target integrity-aware editing rather than blind JSON round-trips.

## Links

- Repo: https://github.com/mubix/bills_must_be_paid_editor

## Related

[[scrap-scrap-editor]] · [[no-asteroids-editor]] · [[pal-edit]] · [[lx-save-editor]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]]