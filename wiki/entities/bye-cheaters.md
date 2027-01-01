---
title: Bye Cheaters
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/aitoordev__bye-cheaters.md
updated: 2027-01-01
confidence: medium
---

# Bye Cheaters

**Bye Cheaters** (aitoordev/bye-cheaters) is a free, self-hosted **Windows PC-check scanner** and **staff review panel** for game-server operators. Staff pick a supported title and issue a PIN; the player runs a **C# .NET Framework 4.8** scanner; findings appear on a dependency-free **Node.js 24** panel whose reports stay in a **local database** on the operator's machine. (source: wiki/sources/descriptions/aitoordev__bye-cheaters.md)

The project is aimed at self-hosted anti-cheat screening and screenshare-style moderation for competitive communities. It supports **17 games**, including **FiveM**, **Rust**, and **Minecraft**.

## Workflow

1. Staff select a supported title and issue a **PIN**.
2. The player runs the Windows scanner.
3. Findings appear in a **private review panel**.
4. Reports remain on the operator host; the tool **never bans players automatically**.

## Evidence lanes

The scanner collects Windows forensic evidence across:

- Running processes and DLLs loaded into the game
- Hidden or overlay windows
- Drivers and DMA-related PCI devices
- Memory strings
- Prefetch and similar execution artifacts
- Deleted-file traces and unsigned executables
- Defender history and Steam accounts
- FiveM file integrity and Minecraft mod contents
- Mouse macros

It ships **example signatures** so operators can add their own. Treat scanner hits as staff-review evidence; corroborate before any sanction, as described in [[detector-operations]].

## Positioning

Sits beside other consent-style PC-check and screenshare scanners such as [[aeterna-rongroi]] (FiveM), [[error-pc-check]] (Minecraft Java staff panel), [[custos]], [[eagle-eye]], and [[ss-rice]]. Unlike cloud-backed panels such as [[error-pc-check]], Bye Cheaters keeps reports in a local operator database.

## Links

- Repo: https://github.com/aitoordev/bye-cheaters

## Related

[[aeterna-rongroi]] · [[error-pc-check]] · [[custos]] · [[eagle-eye]] · [[ss-rice]] · [[dexcheck]] · [[screenshare-signatures]] · [[pc-cheat-checking-rulebook]] · [[detector-operations]] · [[overviews/anti-cheat]]
