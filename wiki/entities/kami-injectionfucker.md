---
title: Kami-InjectionFucker
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/EverVerity__Kami-InjectionFucker.md
updated: 2026-12-11
confidence: medium
---

# Kami-InjectionFucker

**Kami-InjectionFucker** is a forensic analysis and JVM injection detection engine designed for Minecraft screenshare verification and game security auditing on Windows. Written in Rust, it provides a lightweight, high-performance forensic tool to verify game integrity and detect cheat clients. (source: wiki/sources/descriptions/EverVerity__Kami-InjectionFucker.md)

## Core Capabilities

- **Memory Pattern Scanner:** Features a high-performance, case-insensitive memory pattern scanner that inspects active JVM memory to detect unauthorized modifications, dynamic Java agents, and inline hooks.
- **System Integrity Audits:** Audits Windows system integrity, including checks for known vulnerable kernel drivers (BYOVD) often used to bypass or disable game protections.
- **Filesystem Journal Analysis:** Inspects filesystem journals (such as NTFS USN journal and master file table records) to trace file creation, deletion, manual tampering, and alternate data stream (ADS) usage.
- **Stealth and Read-Only Operation:** Designed to run strictly offline and in read-only mode, detecting anti-forensics techniques without leaving background processes, log trails, or system traces that could alert cheat software.

## Links

- Repo: https://github.com/EverVerity/Kami-InjectionFucker

## Related

[[jvm-inspector]] · [[jaranalyzer]] · [[hapiscanner]] · [[gprzss]] · [[screenshare-signatures]] · [[byovd]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]
