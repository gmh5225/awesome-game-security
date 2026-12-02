---
title: ANI DeviceTree Forge
kind: entity
topics: [mobile-security, reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/Miustone__ANI-DeviceTree-Forge.md
updated: 2026-12-02
confidence: medium
---

# ANI DeviceTree Forge

**ANI-DeviceTree-Forge** (Miustone/ANI-DeviceTree-Forge) is a **read-only on-device collection** and **cloud generation** toolkit for Android devices that lack an existing custom recovery or ROM device tree. Users flash one **AROMA-Next-Installer** ZIP from **Magisk**, **KernelSU**, **APatch**, or custom recovery to gather compact partition and metadata dumps, then trigger **GitHub Actions** workflows that build complete device trees and optionally compile recovery images. (source: wiki/sources/descriptions/Miustone__ANI-DeviceTree-Forge.md)

## Stack

| Layer | Role |
|-------|------|
| On-device | POSIX shell scripts; compact dumps; hardware probing; optional local-only vendor blob export for private builds |
| Generators | Python (including **twrpdtgen** integration) |
| CI | TWRP, OrangeFox, PBRP, LineageOS / AOSP bringup skeletons; optional recovery image builds |

Modern layouts covered include **A/B slots**, **dynamic partitions**, **GKI `vendor_dlkm` modules**, and **vendor_boot** parsing. Collection is read-only relative to the live system—aimed at maintainers, porting engineers, and security or reverse-engineering researchers who need structured boot, recovery, HAL, and vendor metadata.

## Links

- Repo: https://github.com/Miustone/ANI-DeviceTree-Forge (On-device TWRP/OrangeFox/PBRP recovery and AOSP/LineageOS device tree generator via ANI touch GUI and GitHub Actions from compact dumps)

## Related

[[overviews/mobile-security]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[android-boot-image-editor]] · [[android-bootable-recovery-ofrp]] · [[kernel-devicetree]] · [[magisk]] · [[kernelsu]] · [[apatch]] · [[flashkit]] · [[awesome-android-aosp]] · [[pixel-flasher]]