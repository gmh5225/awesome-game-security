---
title: ZyGuard
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/PotFasterFiji__ZyGuard.md
updated: 2026-12-15
confidence: high
---

# ZyGuard

**ZyGuard** is a Windows-based client-side anti-cheat scanner designed to assist Minecraft server staff and administrators in auditing active Java game sessions for unauthorized cheat clients, modifications, and macro indicators. (source: wiki/sources/descriptions/PotFasterFiji__ZyGuard.md)

## Inspection Engine

ZyGuard conducts deep live audits of running JVM instances:
*   **JVMTI Agent & JVM Diagnostics:** Uses a bundled JVM Tool Interface (JVMTI) agent alongside standard diagnostics to inspect the active Java process.
*   **Structure & Memory Audits:** Analyzes memory strings, class loaders, constant pools, and scans for dynamically injected native code.
*   **Thread & Module Verification:** Examines module ownership, thread execution patterns, and active process hooks.

## Input & Macro Detection

To flag automated gameplay systems and hardware emulation, the scanner reviews mouse-button timing indicators and click patterns, detecting macro systems and injection-based client frameworks.

## Reporting

The scanner generates detailed, structured reports in HTML, JSON, and plain text formats, enabling server moderators and administrators to inspect objective forensic evidence before applying punishments.

## Links

- Repo: https://github.com/PotFasterFiji/ZyGuard

## Related

[[ezcatch]] · [[aerion-scanner]] · [[avgar-anticheats]] · [[kami-injectionfucker]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]
