---
title: ss-rice
kind: entity
topics: [anti-cheat, game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/Plyxen__ss-rice.md
  - wiki/sources/README-categories.md
updated: 2026-12-22
confidence: high
---

# ss-rice

**ss-rice** (Plyxen/ss-rice) — a lightweight, read-only player screenshare scanner and check utility written in **Rust** to detect Counter-Strike (CS:GO, CS2) and Minecraft cheat traces on Windows. (source: wiki/sources/descriptions/Plyxen__ss-rice.md)

## Features & Collectors

As a non-destructive manual anti-cheat check utility, `ss-rice` implements multiple local forensics collectors:
* **Running Processes & Memory:** Scans running processes and game memory to detect unauthorized modifications and active cheat modules.
* **FileSystem & Directory Auditing:** Checks modified files, recent directories, and Minecraft mods for suspicious JAR or EXE signatures.
* **System Settings & Registry:** Inspects Windows Registry keys, UserAssist, and other execution-trace locations.
* **Browser History:** Audits recent downloads and browser history files to find evidence of cheat downloads or anti-forensic cleaning tools.

## Architecture

* **Offline & Read-Only:** Operates locally on the system without modifying system configurations, installing persistent background drivers, or performing external network transmissions.
* **Interactive Reporting:** Emits a styled, interactive **HTML report** and a corresponding detailed text log file for moderators to manually review findings.

## Audience

Designed for **competitive gaming communities**, **game server moderators**, and **security researchers** who perform manual, consent-gated screenshare PC checks rather than relying purely on fully automated kernel-level anti-cheats.

## Links

- Repo: https://github.com/Plyxen/ss-rice

## Related

[[error-pc-check]] · [[kami-injectionfucker]] · [[zyguard]] · [[gprzss]] · [[screenshare-signatures]] · [[overviews/anti-cheat]]
