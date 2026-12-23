---
title: SPECTRA
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/Armatura-Create__spectra.md
updated: 2026-12-23
confidence: high
---

# SPECTRA

**SPECTRA** (Armatura-Create/spectra) is an open-source, portable Windows player-check client and system scanner designed for Counter-Strike 2 (CS2) community administrators to verify game integrity on-demand. Written in **Rust** and built with **Tauri**, it performs local system scans to detect potential cheats and tampering indicators, utilizing a declarative, lightweight rules engine to analyze system forensics. It generates secure, signed reports for self-hosted backends while supporting real-time screen sharing and voice communication between the player and the administrator during inspection. (source: wiki/sources/descriptions/Armatura-Create__spectra.md)

## Core Capabilities & Forensics

SPECTRA acts as a non-invasive, consent-gated desktop check utility with several diagnostic and forensic lanes:
- **System Forensics** — Analyzes local Windows execution traces and system states, including Prefetch files, BAM/PCA data, system registry hives, driver logs, and Windows event logs.
- **Rule Engine** — Uses a declarative, lightweight signature/rule matching engine to evaluate system artifacts for tampering or cheat footprints.
- **Secure Reporting** — Generates secure, cryptographically signed reports that are directly uploaded to self-hosted administrator backends, ensuring the integrity of the collected telemetry against local tampering.
- **Live Media Sharing** — Integrates real-time screen sharing and voice communication to facilitate active administrator-guided inspection sessions.

## Security & Privacy Design

To align with modern security standards and protect player privacy, SPECTRA incorporates several restrictive boundaries:
- **Data Minimization** — Limits the scope of collected diagnostic telemetry to relevant game integrity artifacts rather than sweeping personal files.
- **Least Privilege** — Runs with minimal process query privileges to perform its local user-mode inspections.
- **RCE Prevention** — Restricts and hardens command channels from the administrator server to prevent remote code execution (RCE) on the player's host.

## Links

- Repo: https://github.com/Armatura-Create/spectra

## Related

[[custos]] · [[ss-rice]] · [[eagle-eye]] · [[cheatsweep]] · [[screenshare-signatures]] · [[overviews/anti-cheat]] · [[concepts/static-runtime-evidence]] · [[concepts/detector-operations]]
