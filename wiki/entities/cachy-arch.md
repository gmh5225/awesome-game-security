---
title: cachy-arch
kind: entity
topics: [anti-cheat, linux-kernel]
sources:
  - wiki/sources/descriptions/vylness__cachy-arch.md
updated: 2026-12-26
confidence: high
---

# cachy-arch

**cachy-arch** (vylness) is an automated Bash script and setup utility designed to configure the **CachyOS Easy Anti-Cheat (EAC) Linux v2** boot path on a standard, plain **Arch Linux** installation. It enables users to run EAC-protected titles like *Fortnite* without requiring a full operating system reinstallation. The utility functions as a platform-integrity and secure-boot compliance helper, aligning standard Arch systems with official CachyOS boot-security specifications. (source: wiki/sources/descriptions/vylness__cachy-arch.md)

## Core Capabilities

- **EAC Boot-Chain Automation:** Automatically installs the pre-signed **CachyOS EAC kernel** (`linux-cachyos-eac`) and the signed **systemd-boot** bootloader, fulfilling EAC's strict kernel-level chain-of-trust expectations. (source: wiki/sources/descriptions/vylness__cachy-arch.md)
- **Secure Boot Enrollment:** Automates Secure Boot key management using `sbctl` to enroll necessary CachyOS CA certificates into the system's UEFI firmware. (source: wiki/sources/descriptions/vylness__cachy-arch.md)
- **Multi-Bootloader Support:** Configures a dedicated firmware boot entry to satisfy EAC requirements while supporting multiple underlying bootloader options, including Limine, rEFInd, and GRUB. (source: wiki/sources/descriptions/vylness__cachy-arch.md)
- **Hardware and Driver Auditing:** Performs pre-installation system compatibility checks for TPM 2.0 and IOMMU, handles NVIDIA proprietary driver integration, and places a desktop shortcut for quick on-demand rebooting into the EAC-compliant environment. (source: wiki/sources/descriptions/vylness__cachy-arch.md)

## Positioning

Parallels other Arch-focused and custom Linux distribution compatibility scripts for EAC Linux v2, such as [[fortnite-arch]] (Helyosfer's automated script), [[cachyos-eac-secure-boot]] (unicbda-droid's documentation guide), [[easyanticheat-voidlinux]] (Void Linux shims), [[gentoo-eac-v2-fortnite]] (Gentoo suite), and [[eacv2-artix-linux]] (Artix), offering a direct bash-automated secure-boot setup specifically optimized for vanilla Arch Linux. (source: wiki/sources/descriptions/vylness__cachy-arch.md)

## Links

- Repo: https://github.com/vylness/cachy-arch

## Related

[[fortnite-arch]] · [[cachyos-eac-secure-boot]] · [[eac-compliance]] · [[easy-anti-cheat]] · [[gentoo-eac-v2-fortnite]] · [[eacv2-artix-linux]] · [[overviews/anti-cheat]] · [[concepts/linux-kernel]]
