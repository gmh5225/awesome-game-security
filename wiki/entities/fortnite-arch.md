---
title: fortnite-arch
kind: entity
topics: [anti-cheat, linux-kernel]
sources:
  - wiki/sources/descriptions/Helyosfer__fortnite-arch.md
updated: 2026-12-14
confidence: high
---

# fortnite-arch

**fortnite-arch** (Helyosfer) is a Bash script and automated setup utility designed to configure standard Arch Linux installations to play Fortnite under **Easy Anti-Cheat (EAC) Linux v2**. The project automates the complex steps required to establish a platform-compliant, secure boot environment without compromising the user's primary desktop setup, serving as a compatibility helper rather than an anti-cheat bypass. (source: wiki/sources/descriptions/Helyosfer__fortnite-arch.md)

## Core Capabilities

- **EAC Linux v2 Integration:** Integrates with **CachyOS's** signed kernel and `eac-setup` tool to comply with EAC's strict platform trust requirements (Secure Boot, TPM 2.0, kernel lockdown, and BPF LSM). (source: wiki/sources/descriptions/Helyosfer__fortnite-arch.md)
- **Automated System Audits:** Features a diagnostic engine (`doctor`) to verify Secure Boot status, kernel signatures, lockdown settings, and NVIDIA driver compatibility, offering automated corrections (`fix`) for common misconfigurations. (source: wiki/sources/descriptions/Helyosfer__fortnite-arch.md)
- **Btrfs System Recovery:** Automates the creation of read-only Btrfs system snapshots prior to installation and system modifications, generating detailed local recovery guides (`GERI-YUKLE.txt`) for system administrators. (source: wiki/sources/descriptions/Helyosfer__fortnite-arch.md)
- **Driver and Repository Management:** Automatically manages pacman repositories for CachyOS and resolves NVIDIA driver lockups through targeted power management and VKD3D-proton adjustments. (source: wiki/sources/descriptions/Helyosfer__fortnite-arch.md)

## Positioning

Parallels other distro-specific and custom gaming OS projects configured for EAC Linux v2 attestation, such as [[eacv2-artix-linux]] (Artix), [[eac-nix]] (NixOS), [[gentoo-eac-v2-fortnite]] (Gentoo), and [[tgos]] (Bazzite-derived), representing a standard Arch Linux companion for dual-boot and secure platform compliance. (source: wiki/sources/descriptions/Helyosfer__fortnite-arch.md)

## Links

- Repo: https://github.com/Helyosfer/fortnite-arch

## Related

[[cachyos-eac-secure-boot]] · [[eac-compliance]] · [[easy-anti-cheat]] · [[tgos]] · [[eacv2-artix-linux]] · [[overviews/anti-cheat]] · [[concepts/linux-kernel]]
