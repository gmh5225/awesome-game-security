---
title: StepX Neo Temp Root
kind: entity
topics: [mobile-security]
sources:
  - wiki/sources/descriptions/cv-superding__stepx-neo-temp-root.md
updated: 2026-12-19
confidence: medium
---

# stepx-neo-temp-root

A temporary root exploitation and reproduction guide for the StepX Neo Android device without unlocking its bootloader. It leverages a Use-After-Free (UAF) vulnerability in the Wacom HID driver to escalate privileges, temporarily disable SELinux, and late-load KernelSU-Next as a loadable kernel module (LKM). (source: wiki/sources/descriptions/cv-superding__stepx-neo-temp-root.md)

## Exploit Stack

- **Kernel Vulnerability:** Exploits CVE-2026-99491, a Use-After-Free (UAF) vulnerability in the Wacom HID driver.
- **Privilege Escalation & SELinux Bypass:** Achieves local privilege escalation to root, temporarily disables SELinux enforcement, and boots/late-loads KernelSU-Next.
- **Audio HAL Bootloop Mitigation:** Employs an arm64 exploit binary designed to safely handle the background daemon installation while bypassing common audio hardware abstraction layer (HAL) bootloops.
- **Automation Tooling:** Includes shell scripts and pre-configured KernelSU-Next symbol offsets tailored for the StepX Neo's kernel environment.

## Use Cases

Security researchers and Android security analysts exploring:
- Kernel-level privilege escalation on GKI / Android devices.
- Locked-bootloader transient root environments.
- In-memory late-loading of root and KernelSU environments on custom Android hardware. (source: wiki/sources/descriptions/cv-superding__stepx-neo-temp-root.md)

## Links

- Repo: https://github.com/cv-superding/stepx-neo-temp-root

## Related

[[overviews/mobile-security]] · [[mobile-anti-cheat]] · [[mobile-trust-boundaries]] · [[umamiroot]] · [[dirtywrap-android]]
