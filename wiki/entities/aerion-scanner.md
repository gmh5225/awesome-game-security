---
title: AerionScanner
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/aerys-ex__AerionScanner.md
updated: 2026-11-29
confidence: medium
---

# AerionScanner

**Read-only Windows** PowerShell screenshare helper for **Minecraft** competitive moderation: gathers launcher and game **logs**, scans them for known hacked-client, module, and exploit strings, and emits a **local summarized report** plus zipped artifacts—**no network uploads** and no automated ban verdict. (source: wiki/sources/descriptions/aerys-ex__AerionScanner.md)

## Collection

Discovers logs from **vanilla and third-party launchers**, copies **recent and latest** logs (including **gzip**) even while the game is running. Checks installed **mods and JAR names**, cheat-like **file and folder names** under common user paths, **Windows Recent** items, and optional **Prefetch** when run elevated.

## Scan model

Large **keyword lists** flag suspicious client, module, and exploit indicators in log text. Output is **evidence for staff review**, not a standalone cheat conviction—comparable log-centric triage beside deep JAR bytecode tools such as [[jaranalyzer]] or live JVM audits such as [[jvm-inspector]].

## Distinction

Unlike broad multi-module forensic runners such as [[gprzss]] or portable Rust JAR hash scanners such as [[ezcatch]], AerionScanner centers on **PowerShell log harvesting + string matching** with a batch wrapper for **Windows 10/11**, prioritizing fast screenshare evidence over full filesystem or memory forensics.

## Links

- Repo: https://github.com/aerys-ex/AerionScanner

## Related

[[gprzss]] · [[ezcatch]] · [[jvm-inspector]] · [[avgar-anticheats]] · [[screenshare-signatures]] · [[hapiscanner]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]