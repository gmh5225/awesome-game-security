---
title: DFRoot Pipa
kind: entity
topics: [mobile-security, game-hacking]
sources:
  - wiki/sources/descriptions/Sayan201__dfroot-pipa.md
updated: 2026-12-30
confidence: medium
---

# DFRoot Pipa

**DFRoot Pipa** (Sayan201/dfroot-pipa) is an Android application that provides temporary root on the Xiaomi Pad 6 (codename pipa) running Android 14, without unlocking the bootloader or modifying partitions. Root lasts only for the current boot and does not survive a reboot. (source: wiki/sources/descriptions/Sayan201__dfroot-pipa.md)

## Architecture

The project is a device-specific fork of DFRoot. It uses the DirtyFrag page-cache write primitive (CVE-2026-43284) to load a custom kernel module, followed by a SukiSU-Nova compatible [[kernelsu|KernelSU]] driver. (source: wiki/sources/descriptions/Sayan201__dfroot-pipa.md)

| Component | Implementation |
|-----------|----------------|
| Companion app | Mainly Java |
| Native JNI payloads | C and assembly |
| Loadable kernel modules | C |
| Build tooling | Gradle and CMake; loading is gated to the exact supported kernel vermagic |

## Positioning

The reversible, boot-scoped root makes the tool relevant to mobile privilege-escalation research and to analysts who need a rooted environment on this tablet for application and kernel inspection. (source: wiki/sources/descriptions/Sayan201__dfroot-pipa.md)

It is a sibling of [[dirty-frag]], another DFRoot fork built on CVE-2026-43284. [[umamiroot]] also uses that CVE for late-load kernel root on Samsung devices. [[o3root]] and [[stepx-neo-temp-root]] follow the same device-specific temporary-root pattern with other CVEs, and [[dirtywrap-android]] covers a separate page-cache primitive. Kernel source for the same tablet is listed at [[android-kernel-xiaomi-pipa]].

## Links

- Repo: https://github.com/Sayan201/dfroot-pipa
- CVE: CVE-2026-43284

## Related

[[overviews/mobile-security]] · [[overviews/cheat]] · [[overviews/game-hacking]] · [[mobile-anti-cheat]] · [[dirty-frag]] · [[umamiroot]] · [[dirtywrap-android]] · [[o3root]] · [[stepx-neo-temp-root]] · [[kernelsu]] · [[android-kernel-xiaomi-pipa]]
