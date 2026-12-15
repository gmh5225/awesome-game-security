---
title: Task Scheduler
kind: concept
topics: [game-development, windows-kernel]
sources:
  - wiki/sources/README-categories.md
  - wiki/sources/descriptions/shiyi278314-eng__ACEThrottle.md
updated: 2026-12-15
confidence: high
---

A task scheduler manages the execution of tasks or processes, often at specified times or in response to system events. In game security, understanding task schedulers can be relevant for analyzing how persistent cheats might operate (e.g., launching with the system) or for anti-cheat systems that need to schedule background scans or updates.

## Key Aspects
*   **Automated Execution:** Running programs or scripts without direct user intervention.
*   **System Integration:** How schedulers interact with the operating system and its processes.
*   **Persistence Mechanisms:** How malicious software can use schedulers to maintain presence.
*   **Resource Throttling Daemons:** Background utilities can deploy persistent, silent monitor tasks or daemons via Task Scheduler to continuously enforce system restrictions on resource-heavy processes. For example, [[acethrottle]] deploys a persistent background daemon via Windows Task Scheduler to continuously restrict Tencent ACE anti-cheat CPU core affinity and EcoQoS settings (source: wiki/sources/descriptions/shiyi278314-eng__ACEThrottle.md).

## Relevant Tools
*   `TaskScheduler`: A library for managing tasks.
*   [[acethrottle]] — A utility that registers a silent background task scheduler daemon to persistently enforce SGuard64 CPU core affinity and efficiency modes (source: wiki/sources/descriptions/shiyi278314-eng__ACEThrottle.md).
