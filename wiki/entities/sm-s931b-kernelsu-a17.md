---
title: SM-S931B KernelSU A17
kind: entity
topics: [mobile-security, game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/Maxim-Root__SM-S931B_KernelSU-A17.md
updated: 2026-12-05
confidence: medium
---

# SM-S931B KernelSU A17

Custom **Samsung Galaxy S25 (SM-S931B)** Android kernel build targeting **Android 17** / **One UI 9.0** stock **Linux 6.6 GKI** firmware (**S931BXXUCDZIF**). Integrates **[[kernelsu]]** in-tree for kernel-based root and ships **SUSFS** root-hiding alongside Samsung-style open-source kernel sources, a `kernel_platform` tree, vendor blobs, helper scripts, and a GKI entry point via `build_kernel_GKI.sh`. The workflow follows Qualcomm **msm-kernel** and **Generic Kernel Image** patterns—**Bazel** / **kleaf** rules with Python and shell tooling—with primary implementation in kernel **C** and upstream **Rust** where applicable. Aimed at mobile security researchers, reverse engineers, and power users who need privileged kernel access to study **root detection**, **mobile anti-cheat** behavior, instrumentation, and low-level system modification on flagship Samsung hardware. (source: wiki/sources/descriptions/Maxim-Root__SM-S931B_KernelSU-A17.md)

Listed under Cheat / Android Kernel Source. Sits beside other Samsung KernelSU OEM trees such as [[a146b-ksu]] and [[android-kernel-samsung-sm7150]], and GKI Qualcomm flagship ports such as [[rooturk-kernel]] / [[oppo-oplus-realme-sm8750]]; SUSFS and integrity-hide research overlaps [[susfs-lkm-loader]], [[android-kernel-meizu-mblu21]], and [[mobile-trust-boundaries]].

## Links

- Repo: https://github.com/Maxim-Root/SM-S931B_KernelSU-A17

## Related

[[overviews/mobile-security]] · [[overviews/game-hacking]] · [[kernelsu]] · [[susfs-lkm-loader]] · [[a146b-ksu]] · [[android-kernel-samsung-sm7150]] · [[root-my-galaxy]] · [[knoxpatch]] · [[mobile-trust-boundaries]]