---
title: UmamiRoot
kind: entity
topics: [mobile-security, game-hacking, anti-cheat]
sources:
  - wiki/sources/descriptions/HazY-Codes__UmamiRoot.md
updated: 2026-12-16
confidence: high
---

# UmamiRoot

UmamiRoot is an open-source, Kotlin and Java-based Android rooting application designed to stage, update, and manage various KernelSU and KernelSU-Next solutions on Samsung Galaxy devices. (source: wiki/sources/descriptions/HazY-Codes__UmamiRoot.md)

It achieves a Knox-safe, late-load kernel root on GKI 2.0 devices running Linux kernels from 5.10 to 6.18 by leveraging unprivileged kernel vulnerabilities like [[dirty-frag]] (CVE-2026-43284) or UniRoot. The tool bypasses modern Samsung kernel-level mitigations such as Kernel Data Protection (KDP), Real-time Kernel Protection (RKP), and DEFEX using custom on-device raw-DEFLATE scanning and in-place module injection. It allows mobile security researchers and reverse engineers to run a kernel-level superuser manager and load runtime LKMs (Loadable Kernel Modules) while keeping Knox security counters intact. (source: wiki/sources/descriptions/HazY-Codes__UmamiRoot.md)

## Key Features

- **Samsung-Specific Exploitation & Bypass**: Specially crafted to bypass Samsung security layers including Kernel Data Protection (KDP), Real-time Kernel Protection (RKP), and DEFEX.
- **Knox-Safe In-Memory Rooting**: Uses late-load in-memory root orchestrations based on UniRoot and KernelSU to manage runtime LKM loading without permanently blowing the Knox e-fuse.
- **Vulnerability Lever**: Employs unprivileged kernel vulnerabilities like [[dirty-frag]] on GKI 2.0 devices (Linux kernels 5.10–6.18) for ephemeral/temporary privilege escalation.
- **Custom Scanner & Injection**: Implements custom on-device raw-DEFLATE scanning and in-place module injection.

## Links

- Repo: https://github.com/HazY-Codes/UmamiRoot

## Related

[[overviews/mobile-security]] · [[overviews/game-hacking]] · [[dirty-frag]] · [[kernelsu]] · [[knoxpatch]]
