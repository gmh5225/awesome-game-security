---
title: RootSentry (Android)
kind: entity
topics: [mobile-security, anti-cheat]
sources:
  - wiki/sources/descriptions/guampuser__RootSentry.md
updated: 2026-12-06
confidence: medium
---

# RootSentry (Android)

Defensive **Android root-detection scanner** (guampuser) that runs hundreds of documented checks and exports a **transparency ledger** per check: what a positive finding proves, what it does not prove, and how bypassable it may be. Three tiers: unprivileged in-app **Kotlin** detectors across eighteen categories, a native **NDK** layer using raw syscalls and fork-child probes (harder to hook than JVM-only code), and a standalone **adb shell** script that inspects the device outside any app sandbox. Coverage spans `su` binaries and PATH probing, Magisk / [[kernelsu]] / [[apatch]] artifacts, Xposed and [[frida]] hook indicators, kernel and mount anomalies, SELinux and build properties, emulators, process environment signals, and hardware key attestation, with cross-validation between isolated-process and zygote views. Built with Kotlin, C++ (NDK), and supporting Python tooling; read-only scans, no network code, package visibility only for manager detection—aimed at security engineers and mobile anti-cheat researchers auditing detector logic or assessing what root/tampering signals a game or banking app could see on **Android 7.0+**. (source: wiki/sources/descriptions/guampuser__RootSentry.md)

Not to be confused with [[rootsentry]] (cognis-digital; Python cross-platform mobile RASP CLI/library with fleet scoring and MITRE ATT&CK mapping).

Sits in the defender-side root-detection audit lane beside [[rootect]], [[duck-detector-refactoring]], [[litmus]], and [[applist-detector]]—opposite root-hide modules and instrumentation bypass tooling.

## Links

- Repo: https://github.com/guampuser/rootsentry

## Related

[[overviews/mobile-security]] · [[mobile-anti-cheat]] · [[rootsentry]] · [[rootect]] · [[root-detection-low-level]] · [[litmus]] · [[magisk]] · [[frida]]