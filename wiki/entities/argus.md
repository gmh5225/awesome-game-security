---
title: Argus
kind: entity
topics: [anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/daheung__Argus.md
updated: 2026-12-15
confidence: high
---

# Argus

**Argus** (daheung/Argus) is an open-source anti-cheat and Endpoint Detection and Response (EDR) system designed for Windows x64 environments to protect game processes and monitor system activity in real time. Written in C++, it combines a kernel-mode minifilter driver with a user-mode agent to manage game registration, enforce protection policies, and log security events. (source: wiki/sources/descriptions/daheung__Argus.md)

README category: Anti Cheat / Open Source Anti Cheat System.

## Core Features

- **Process Protection:** Restricts process access via handle stripping and access-rights filtering to protect the game's memory space from unauthorized manipulation. (source: wiki/sources/descriptions/daheung__Argus.md)
- **Process Isolation:** Blocks unauthorized child-process creation to isolate the running game environment. (source: wiki/sources/descriptions/daheung__Argus.md)
- **Image Load Filtering:** Validates and filters loaded images to detect injection and unauthorized dynamic-link libraries (DLLs). (source: wiki/sources/descriptions/daheung__Argus.md)
- **Kernel-Level Event Auditing:** Audits registry, file, process, and thread operations, providing deep system telemetry for game security and anti-tamper verification. (source: wiki/sources/descriptions/daheung__Argus.md)
- **Policy-Based Threat Detection:** Integrates threat detection using Sigma rules to detect and flag suspicious system activities. (source: wiki/sources/descriptions/daheung__Argus.md)

## Positioning

Argus provides a robust, production-adjacent demonstration of a hybrid kernel-user security architecture. While Minecraft server plugins like [[argus-ac]] and [[argus-minecraft-anticheat]] operate on the Java/game layer, Argus operates directly inside Ring 0 to secure the Windows host, standing alongside other open-source Windows kernel-mode solutions such as [[anticheat-driver]] (spoon0x), [[sentinelac]], and [[aegis-anti-cheat]].

## Peers

[[anticheat-driver]] · [[sentinelac]] · [[aegis-anti-cheat]] · [[verdict]] · [[concepts/kernel-callbacks]] · [[overviews/anti-cheat]]
