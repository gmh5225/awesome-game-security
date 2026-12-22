---
title: RebirthRoot
kind: entity
topics: [mobile-security, reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/xplicit-dev__RebirthRoot.md
updated: 2026-12-22
confidence: high
---

# RebirthRoot

RebirthRoot is an Android in-memory temporary root frontend that leverages Shizuku to execute local privilege escalation (LPE) exploits written in C and obtain a reboot-reversible superuser environment. It targets kernel vulnerabilities CVE-2026-143466 and CVE-2026-143204 to bypass Kernel Address Space Layout Randomization (KASLR), leak process credentials, overwrite capability sets, and disable SELinux enforcing states without unlocking the bootloader or tripping Knox. (source: wiki/sources/descriptions/xplicit-dev__RebirthRoot.md)

Designed for Android security researchers, reverse engineers, and developers, the application operates non-destructively. It integrates a tracefs-based page frame number (PFN) verification oracle, socket-based calibration, an inline root terminal, and automatic handoff to compatible superuser managers (such as [[magisk]], [[kernelsu]], or [[apatch]]).

## Links

- Repo: https://github.com/xplicit-dev/RebirthRoot (An in-memory Android root frontend built with Shizuku utilizing CVE-2026 exploits)

## Related

[[overviews/mobile-security]] · [[concepts/mobile-trust-boundaries]] · [[magisk]] · [[kernelsu]] · [[apatch]] · [[zygisk]]
