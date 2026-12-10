---
title: The Void
kind: entity
topics: [game-hacking, anti-cheat, windows-kernel, hwid-spoofing]
sources:
  - wiki/sources/descriptions/rhinkcaff__The-Void.md
updated: 2026-12-10
confidence: high
---

# The Void

**The Void** (rhinkcaff) is a Windows-based **hardware identifier (HWID) spoofing utility** written in **C# and C++** designed to modify the hardware and system information read by anti-cheat engines. It offers both **temporary boot-session spoofing** and **permanent modification modes**, utilizing a one-click rollback function with pre-apply snapshots to prevent permanent system instability. The tool targets multiple hardware telemetry vectors, including **SMBIOS data, disk volume serials, network MAC addresses, GPU details, and registry keys**. It is primarily utilized in game security research, reverse engineering, and ban evasion against premier kernel-level anti-cheat solutions like Riot Vanguard, Easy Anti-Cheat, and BattlEye. (source: wiki/sources/descriptions/rhinkcaff__The-Void.md)

Unlike single-vector spoofers, The Void addresses several hardware layers simultaneously and integrates safety-first snapshots to recover original system identities. It functions in the same category as other pre-boot and kernel-level hardware spoofing solutions such as [[perfectsmbios]] and [[hwid-kernel-spoofer]].

## Links

- Repo: https://github.com/rhinkcaff/The-Void

## Related

[[hwid-spoofing]] · [[perfectsmbios]] · [[hwid-kernel-spoofer]] · [[negativespoofer]] · [[cashierscissors-hwid-spoofer-robrun-rust-tarkov-fortnite]] · [[wmi-static-spoofer]] · [[overviews/game-hacking]] · [[overviews/anti-cheat]] · [[overviews/windows-kernel]]
