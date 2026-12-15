---
title: ACEThrottle
kind: entity
topics: [anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/shiyi278314-eng__ACEThrottle.md
updated: 2026-12-15
confidence: high
---

# ACEThrottle

**ACEThrottle** (shiyi278314-eng) — open-source, lightweight Windows utility designed to restrict the resource consumption of Tencent's Anti-Cheat Expert (ACE) system, specifically SGuard, to mitigate game stuttering and performance drops. Written in C#, it utilizes Windows Image File Execution Options (IFEO) and system scheduling APIs to automatically lower CPU, disk I/O, and memory priorities of ACE processes while optionally boosting game process performance. (source: wiki/sources/descriptions/shiyi278314-eng__ACEThrottle.md)

## Mechanism

ACEThrottle provides persistent, silent user-mode restriction of Tencent ACE / SGuard:
1. **IFEO Integration** — utilizes Windows Image File Execution Options (IFEO) and system scheduling APIs to persistently configure SGuard process priorities.
2. **Resource Throttling** — automatically lowers CPU core affinity bindings, disk I/O priorities, and memory priorities of SGuard processes (such as `SGuard64.exe` and `SGuardSvc64.exe`) using EcoQoS and CPU core affinity.
3. **Task Scheduler Background Daemon** — deploys a silent background daemon via Windows Task Scheduler that continuously enforces affinity bindings and efficiency modes, eliminating the need for a persistent GUI.
4. **Game Performance Boost** — optionally boosts active game process performance while restricting background anti-cheat scanning.

Complements user-mode ACE throttling utilities such as [[fuck-ace]], research-oriented tools like [[anticheattoggle]], and kernel-mode SGuard patchers like [[sguard-limit]].

## Links

- Repo: https://github.com/shiyi278314-eng/ACEThrottle

## Related

[[fuck-ace]] · [[sguard-limit]] · [[anticheattoggle]] · [[overviews/anti-cheat]] · [[overviews/windows-kernel]] · [[concepts/task-scheduler]]
