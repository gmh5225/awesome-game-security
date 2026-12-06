---
title: vphone-windows
kind: entity
topics: [mobile-security, reverse-engineering]
sources:
  - wiki/sources/descriptions/atomsprout__vphone-windows.md
  - wiki/sources/README-categories.md
updated: 2026-12-06
confidence: medium
---

# vphone-windows

Native **x86-64 Windows** port of the **vphone-linux** QEMU stack: runs a full virtual iPhone with iOS in a normal GPU-accelerated window **without WSL or a Linux VM at runtime**. A patched QEMU fork JIT-translates AArch64 guest code to the host CPU; Apple graphics routes through **reims-vgpu** and **metal2vulkan** to the Windows Vulkan stack. **PowerShell** and **Python** tools launch, control, and script the phone via a **guest-side daemon**. The repo ships Windows build patches, benchmarking and boot-automation experiments, and an optional per-user **NSIS** installer for the emulator bundle. Targets researchers and reverse engineers who need a Windows-hosted whole-device iOS environment for mobile app analysis, security testing, and hands-on iOS behavior study. (source: wiki/sources/descriptions/atomsprout__vphone-windows.md) (source: wiki/sources/README-categories.md)

README category: **IOS Emulator** (~7 links). Complements macOS [[vphone-cli]] / [[vphone-ws]] Virtualization.framework labs and [[darwin-vm]] QEMU Darwin VMs for whole-device iOS RE on Windows hosts.

## Links

- Repo: https://github.com/atomsprout/vphone-windows

## Related

[[overviews/mobile-security]] · [[overviews/reverse-engineering]] · [[vphone-cli]] · [[vphone-ws]] · [[darwin-vm]] · [[hackios-xnu-kernel]] · [[research-rigor]]