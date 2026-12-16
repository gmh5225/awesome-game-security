---
title: UmbrellaSpoofer
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/Umbrella-Spoofer__UmbrellaSpoofer.md
updated: 2026-12-16
confidence: high
---

# UmbrellaSpoofer

**UmbrellaSpoofer** is an open-source, system hardware inventory and snapshot comparison suite written in Go. Designed to audit and verify changes to hardware identifiers (HWIDs), the utility captures pre- and post-workstation configurations and performs a side-by-side comparison. It probes and compares critical SMBIOS baseboard details, disk serial numbers, volume GUIDs/IDs, and network adapter OUI prefixes to generate structured, read-only diffs of system hardware modifications. (source: wiki/sources/descriptions/Umbrella-Spoofer__UmbrellaSpoofer.md)

In the context of game security, reverse engineering, and anti-cheat research, UmbrellaSpoofer serves as a diagnostic and auditing tool. It helps researchers, analysts, and developers verify the efficacy and completeness of HWID spoofers by highlighting which identifiers were successfully altered and which remained unchanged.

- Repo: https://github.com/Umbrella-Spoofer/UmbrellaSpoofer
