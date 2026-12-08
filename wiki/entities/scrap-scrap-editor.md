---
title: SCRAPSCRAP Save Workshop
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/mubix__scrap_scrap_editor.md
updated: 2026-12-08
confidence: medium
---

# SCRAPSCRAP Save Workshop

Unofficial offline save editor for the SCRAPSCRAP PC game (mubix/scrap_scrap_editor). Implemented in Go with a browser UI served over loopback HTTP so players adjust progress without patching the game binary. Users pick save slots, edit inventory quantities, set SCRAP OS levels, and tune upgrade stats within documented per-OS limits. The tool reads and writes gzip-compressed JSON world saves and related progression files, documents on-disk save format version 3, and enforces automatic backups, write locks, and a review step before persisting changes—aimed at controlled single-player manipulation, backup recovery, and transparent inspection of decoded save data for modding or save-format security study. (source: wiki/sources/descriptions/mubix__scrap_scrap_editor.md)

## Usage notes

- Loopback HTTP UI—no in-process injection; persistence is file-level only.
- Bounded edits and review-before-write reduce accidental corruption; backups are part of the expected workflow.

## Links

- Repo: https://github.com/mubix/scrap_scrap_editor

## Related

[[bills-must-be-paid-editor]] · [[no-asteroids-editor]] · [[pal-edit]] · [[lx-save-editor]] · [[netview]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]]