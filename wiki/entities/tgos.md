---
title: tgos
kind: entity
topics: [anti-cheat, linux-kernel]
sources:
  - wiki/sources/descriptions/mattgrass2001-bit__tgos.md
updated: 2026-12-11
confidence: medium
---

# tgos

**TGOS** (Trusted Gaming OS, mattgrass2001-bit) is a prototype Linux-native gaming operating system designed to meet the platform-integrity and security requirements of modern anti-cheat systems. Built as a bootc-derived image on top of **Bazzite**, the distribution uses Python, Shell, and C to configure and measure real Linux security mechanisms. (source: wiki/sources/descriptions/mattgrass2001-bit__tgos.md)

## Core Security Features

TGOS features a **Protected Gaming Mode** that enforces:
- **Kernel Lockdown**: Restricting user-space modifications to the running kernel to prevent runtime tampering.
- **IOMMU Translation**: Mitigating direct memory access (DMA) attacks from malicious hardware peripherals.
- **Disabled kexec**: Preventing the loading and execution of untrusted kernel images without a full system reboot.
- **BPF-LSM Policies**: Leveraging Linux Security Modules (LSM) backed by eBPF to monitor and enforce runtime security rules.
- **Measured Boot and Remote Attestation**: Utilizing Trusted Platform Module (TPM) measurements to verify system state prior to launching protected titles. (source: wiki/sources/descriptions/mattgrass2001-bit__tgos.md)

## Platform Integrity for Anti-Cheats

By bundling these secure configurations, TGOS provides a hardened platform tailored to satisfy the **Easy Anti-Cheat (EAC) Linux v2** requirements. It ensures that competitive gaming can take place in a secure environment while supporting research into anti-cheat compatibility, system state attestation, and OS-level platform trust. (source: wiki/sources/descriptions/mattgrass2001-bit__tgos.md)

## System Management

TGOS provides a dedicated **security status dashboard** and supports **atomic updates** through its bootc-derived image design, allowing players and researchers to keep the OS fully updated and compliant without sacrificing configuration integrity. (source: wiki/sources/descriptions/mattgrass2001-bit__tgos.md)

## Links

- Repo: https://github.com/mattgrass2001-bit/tgos

## Related

[[easy-anti-cheat]] · [[cachyos-eac-secure-boot]] · [[eac-compliance]] · [[tuxgate]] · [[easyanticheat-voidlinux]] · [[gentoo-eac-v2-fortnite]] · [[eac-nix]] · [[overviews/anti-cheat]]
