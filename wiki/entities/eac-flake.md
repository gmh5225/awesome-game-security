---
title: EAC Flake
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/albertbogusz__eac-flake.md
updated: 2026-12-16
confidence: high
---

# EAC Flake

**EAC Flake** (albertbogusz) is a **NixOS Nix flake and module** designed to configure and play **Easy Anti-Cheat Linux v2** protected games. It establishes a compliant trust chain utilizing a **CachyOS-signed kernel** and bootloader alongside crucial kernel parameters such as kernel lockdown and the BPF LSM. (source: wiki/sources/descriptions/albertbogusz__eac-flake.md)

## Key Features

- **CachyOS-Signed Kernel & Bootloader** — Sets up a dedicated boot entry using a pre-signed kernel and bootloader from CachyOS to comply with EAC v2's attestation policies.
- **Secure Boot Key Enrollment** — Integrates automated Secure Boot key enrollment utilizing `sbctl` to import the CachyOS signing key directly into the system's UEFI firmware.
- **Kernel-Level Enforcement** — Configures security-hardening kernel parameters, including **kernel lockdown** and **BPF LSM** (Linux Security Module), required by EAC.
- **Systemd Integration** — Packages and configures systemd-based Easy Anti-Cheat services and sockets to verify and maintain game integrity.

## Positioning

EAC Flake parallels other declarative NixOS modules and configurations for Linux anti-cheat compliance, such as [[eac-nix]] (d1shburn), [[nix-cachyos-eac]] (TXG0Fk3), and [[nixos-eac]] (jaxxen-dev), providing an automated and reproducible boot-trust path for Linux gaming.

## Links

- Repo: https://github.com/albertbogusz/eac-flake

## Related

[[eac-nix]] · [[nix-cachyos-eac]] · [[nixos-eac]] · [[cachyos-eac-secure-boot]] · [[easy-anti-cheat]] · [[overviews/anti-cheat]]
