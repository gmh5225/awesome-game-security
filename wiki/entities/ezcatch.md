---
title: EZCatch
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/saturnus25__EZCatch.md
updated: 2026-11-28
confidence: medium
---

# EZCatch

Portable **Windows** desktop tool for **Minecraft Java Edition** screenshare-style integrity review: scans installations for unauthorized clients, cheat modules, and related mods, and exports **searchable HTML/JSON evidence** with **confidence labels**—aimed at server staff and moderators who want documented findings, not automatic bans from a match alone. (source: wiki/sources/descriptions/saturnus25__EZCatch.md)

## Scan engine

**Rust** core analyzes file names, **hashes**, and **JAR contents** across **Fabric**, **Quilt**, **Forge**, and **NeoForge** layouts. Running **Java processes** are correlated with game folders and startup logs. Optional experimental **`jcmd`** or **class-load log** reads support live JVM inspection.

## UI and protocol

**WPF** graphical front end and a **CLI** share a **JSON Lines** protocol. Reports pair hits with **offline rule dictionaries** for repeatable staff review.

## Distinction

Unlike consent-gated networked stacks such as [[hapiscanner]] or [[error-pc-check]], EZCatch is a **standalone portable scanner** with Rust+.NET split—closer to modular forensic runners such as [[gprzss]] but centered on **multi-loader JAR triage** and **exportable confidence-graded reports**.

## Links

- Repo: https://github.com/saturnus25/EZCatch

## Related

[[gprzss]] · [[jaranalyzer]] · [[jvm-inspector]] · [[orchard-obliterator]] · [[avgar-anticheats]] · [[screenshare-signatures]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]