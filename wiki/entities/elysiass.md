---
title: Elysia SS
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/HeatzyV2__ElysiaSS.md
updated: 2026-12-28
confidence: medium
---

# Elysia SS

Read-only **Windows screenshare tool** (HeatzyV2/ElysiaSS) that **Minecraft** server staff use, with the player's consent, to check a PC for cheat clients, injectors, auto clickers, and macro software. Written in **C#** with a French-language **WPF** interface. (source: wiki/sources/descriptions/HeatzyV2__ElysiaSS.md)

## Delivery

Two forms share one engine: a compiled application, or a generated **PowerShell script that compiles the same C# engine in place** on the player's machine. [[avgar-anticheats]] uses a similar PowerShell plus inline C# approach.

## Evidence lanes

| Lane | What is checked |
|------|-----------------|
| Mod JARs | Cheat signatures, class package paths, known hashes, obfuscation heuristics |
| Known-good mods | SHA-1 hashes looked up on **Modrinth** to recognise legitimate mods |
| Windows traces | Prefetch, UserAssist, BAM, USN journal, recycle bin, USB history |
| Live Java process | Suspicious modules and threads, manually mapped code, cheat class paths in memory |

The tool can also monitor live during the screen share. Findings are scored, and reports can be exported or sent to a **Discord webhook**. (source: wiki/sources/descriptions/HeatzyV2__ElysiaSS.md)

## Reading the results

These points are wiki interpretation, not claims made by the project:

- **Read-only is not offline.** Mod hashes go to Modrinth and reports can go to Discord, so consent should cover both transfers.
- **A Modrinth match identifies a published file, not a permitted one.** Server rules still decide whether the mod is allowed, and an unmatched hash may just be a private or custom build.
- **Lanes answer different questions.** Prefetch or BAM entries suggest that something ran earlier; process memory shows what is loaded now. Keep the lane with each finding, as described in [[static-runtime-evidence]].
- **Scores are review evidence.** Corroborate them before any sanction; see [[detector-operations]].

## Links

- Repo: https://github.com/HeatzyV2/ElysiaSS

## Related

[[avgar-anticheats]] · [[jvm-inspector]] · [[ezcatch]] · [[gprzss]] · [[glowsmp-ss]] · [[jaranalyzer]] · [[screenshare-signatures]] · [[detector-operations]] · [[overviews/anti-cheat]]
