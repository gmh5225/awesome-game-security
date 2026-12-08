---
title: No Asteroids Save Editor
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/mubix__no_asteroids_editor.md
updated: 2026-12-08
confidence: medium
---

# No Asteroids Save Editor

Unofficial desktop save editor for the Steam game *No Asteroids* (mubix/no_asteroids_editor). Go binary with an embedded web front end launches a loopback browser UI on Windows so players inspect and modify campaign data without patching the game. The tool discovers Steam Cloud saves and paired world files, documents the JSON wrapper and field semantics in a save-format reference, and supports bounded edits to credits, minerals, suit and ship upgrades, drones, guns, postgame asteroid completion flags, and related inventory while preserving unknown fields, achievements, and mod identifiers. Automatic ZIP backups with checksum manifests, atomic writes, conflict detection, and loopback-only authentication reduce corruption risk during experimentation—useful for modders and for studying reverse-engineered client-side persistence and integrity handling in a commercial title. (source: wiki/sources/descriptions/mubix__no_asteroids_editor.md)

## Usage notes

- File-level persistence only; no in-process injection.
- Steam Cloud–aware discovery; backups and conflict checks are part of the expected edit workflow.

## Links

- Repo: https://github.com/mubix/no_asteroids_editor

## Related

[[bills-must-be-paid-editor]] · [[scrap-scrap-editor]] · [[pal-edit]] · [[lx-save-editor]] · [[netview]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]]