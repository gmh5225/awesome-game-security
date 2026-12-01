---
title: GlowSS (glowsmp-ss)
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/robinb7610-rgb__glowsmp-ss.md
updated: 2026-12-01
confidence: medium
---

# GlowSS (glowsmp-ss)

**Read-only Windows** PowerShell **screenshare scanner** for **Minecraft** competitive **SMP** moderation (Glow SMP). Staff start a scan via a **Discord bot one-time code**; the script collects forensic evidence and matches a **large signature set** without installing software or modifying the player machine. (source: wiki/sources/descriptions/robinb7610-rgb__glowsmp-ss.md)

## Collection scope

Evidence sources include **game process memory**, **injected DLLs**, **launcher profiles** and **mod folders**, **USB detach timing**, **registry** and **event logs**, **running programs**, and **PowerShell history**. Signature coverage spans injectable clients, **Fabric/Forge** cheat mods, **autoclickers**, **macro tools**, **trace cleaners**, and related artifacts—patterns drawn from community open-source screenshare projects and public client fingerprints.

## Workflow and output

A **local progress UI** runs during collection. Results land as a **text report** in the player’s **private screenshare Discord channel** for staff review and cheat detection—not an automated ban verdict.

## Distinction

Compared with broad Python forensic runners such as [[gprzss]] or portable Rust JAR hash scanners such as [[ezcatch]], GlowSS is a **single-script, Discord-gated SMP workflow** combining **wide artifact sweeps** with **community-derived signature packs** in PowerShell.

## Links

- Repo: https://github.com/robinb7610-rgb/glowsmp-ss

## Related

[[gprzss]] · [[ezcatch]] · [[aerion-scanner]] · [[avgar-anticheats]] · [[screenshare-signatures]] · [[hapiscanner]] · [[error-pc-check]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]