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

Native **x86-64 Windows** port of the vphone-linux QEMU stack: runs a full virtual iPhone with GPU-accelerated rendering **without WSL or a Linux VM at runtime**. Patched QEMU JIT-translates AArch64 guest code; Apple graphics path uses reims-vgpu and metal2vulkan on the host Vulkan stack. PowerShell/Python tooling launches and scripts the guest via a daemon. Optional per-user NSIS installer bundles the emulator. (source: wiki/sources/descriptions/atomsprout__vphone-windows.md) (source: wiki/sources/README-categories.md)

README category: **IOS Emulator** (~6 links). Complements macOS [[vphone-cli]] / [[vphone-ws]] Virtualization.framework labs and [[darwin-vm]] QEMU Darwin VMs for whole-device iOS RE on Windows hosts.

## Links

- Repo: https://github.com/atomsprout/vphone-windows

## Related

[[overviews/mobile-security]] · [[overviews/reverse-engineering]] · [[vphone-cli]] · [[vphone-ws]] · [[darwin-vm]] · [[hackios-xnu-kernel]] · [[research-rigor]]