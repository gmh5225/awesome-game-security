---
title: DirtyWrap-Android
kind: entity
topics: [mobile-security, game-hacking, anti-cheat]
sources:
  - wiki/sources/descriptions/HoneyWhiteCloud__DirtyWrap-Android.md
updated: 2026-12-18
confidence: medium
---

# DirtyWrap-Android

A memory-only Android exploit chain that escalates privileges from a standard adb shell to a full root shell using the **DirtyWrap** vulnerability (**CVE-2026-145930**). Designed for Android security research and SELinux domain isolation analysis, it supports Android versions 12 through 17 with Linux kernels from 5.10 to 6.18. It exploits a page-cache write primitive to hijack the `netd` daemon and loads a dynamic kernel module via a complex sequence of SELinux domain transitions. (source: wiki/sources/descriptions/HoneyWhiteCloud__DirtyWrap-Android.md)

Contemporary to other page-cache primitives like Dirty Pipe [[dirtypiperoot]] / [[dirtypipe-android]] and DirtyFrag [[dirty-frag]] (CVE-2026-43284), DirtyWrap bypasses modern Android security architectures entirely in-memory.

## Exploit chain & domain transitions

The privilege escalation path relies on a chain of domain transitions to bypass SELinux restrictions and load kernel-level code:

1. **Page-Cache Write Primitive**: Leverages the DirtyWrap vulnerability to write to page-cache files, hijacking the `netd` daemon.
2. **Domain Transitions**: Stages code execution through `crash_dump`, `libc++` hooks, `init`, and eventually `vendor_modprobe`.
3. **Runtime ELF Parsing**: Dynamically parses ELF headers and symbol tables at runtime to align kernel module variants.
4. **Dynamic Kernel Module Loading**: Supports multiple Android Kernel Module Interface (KMI) versions by embedding variant KOs on the fly.

(source: wiki/sources/descriptions/HoneyWhiteCloud__DirtyWrap-Android.md)

## Links

- Repo: https://github.com/HoneyWhiteCloud/DirtyWrap-Android
- CVE: CVE-2026-145930

## Related

[[overviews/mobile-security]] · [[overviews/game-hacking]] · [[dirty-frag]] · [[dirtypiperoot]] · [[dirtypipe-android]] · [[umamiroot]] · [[kernelsu]]
