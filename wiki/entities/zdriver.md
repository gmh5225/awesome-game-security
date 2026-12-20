---
title: zDriver
kind: entity
topics: [windows-kernel, anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/Autoplay1999__zDriver.md
updated: 2026-12-20
confidence: medium
---

# zDriver

zDriver is an open-source Windows kernel-mode driver and control library written in C++ and Assembly, designed for kernel-level process manipulation and anti-cheat bypass research. It operates as a "driverless module" by hijacking the major function dispatch routine of legitimate system drivers (such as the ACPI driver), eliminating the need to create a standard driver or device object. (source: wiki/sources/descriptions/Autoplay1999__zDriver.md)

## Key Features

- **Major Function Dispatch Hijacking:** Hooks `IRP_MJ_DEVICE_CONTROL` on a legitimate, already loaded driver (like the ACPI driver) to covertly handle communication dispatch routines without triggering typical hook detection by BattlEye or Easy Anti-Cheat. (source: wiki/sources/descriptions/Autoplay1999__zDriver.md)
- **Process Manipulation:** Implements low-level capabilities including virtual memory reading/writing via `MmCopyVirtualMemory`, changing memory protection flags, and suspending or resuming target process execution. (source: wiki/sources/descriptions/Autoplay1999__zDriver.md)
- **Trace Cleaning:** Evades standard kernel load-footprint checks by clearing traces of driver loading from undocumented kernel tables, specifically `PiDDBCacheTable` and `MmUnloadedDrivers`. (source: wiki/sources/descriptions/Autoplay1999__zDriver.md)

## Links

- Repo: https://github.com/Autoplay1999/zDriver

## Related

[[driver-communication]] · [[kernel-pool-scanning]] · [[byovd]] · [[overviews/windows-kernel]] · [[overviews/game-hacking]]
