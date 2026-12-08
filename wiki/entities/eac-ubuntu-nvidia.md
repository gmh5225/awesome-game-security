---
title: eac-ubuntu-nvidia
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/Acourd__eac-ubuntu-nvidia.md
updated: 2026-12-08
confidence: medium
---

# eac-ubuntu-nvidia

**eac-ubuntu-nvidia** (Acourd) is a bilingual **Bash** guided setup assistant for **Debian-family** Linux (Ubuntu, Zorin OS, Linux Mint, Pop!_OS, Debian) that prepares the host for **Easy Anti-Cheat Linux v2**, notably **Fortnite** on **NVIDIA** GPUs under **UEFI Secure Boot**—legitimate platform alignment, not bypass or cheat tooling. (source: wiki/sources/descriptions/Acourd__eac-ubuntu-nvidia.md)

## Automation scope

The script diagnoses the system, backs up **GRUB** configuration, applies required kernel command-line flags such as **`lockdown=integrity`** and disabled **kexec**, and pairs EAC expectations with **Canonical pre-signed NVIDIA** kernel modules instead of conflicting unsigned **DKMS** builds. It supports **dry-run** preview, **uninstall** rollback, a **guided** mode that avoids **MOK** enrollment, and an experimental path for custom kernels with optional MOK key setup. (source: wiki/sources/descriptions/Acourd__eac-ubuntu-nvidia.md)

## Positioning

Targets players and researchers who need reproducible **EAC Linux v2 + Secure Boot + NVIDIA** compliance on common Ubuntu-family desktops without manual kernel and driver troubleshooting. Sits beside Fedora tray maintainer [[nv-guardian]], Arch auditors [[eac-compliance]], unsupported-distro guides [[gentoo-eac-v2-fortnite]], [[epic-fortnite-opensuse]], [[eacv2-artix-linux]], and Nix stacks [[nixos-eac]] / [[eac-nix]] within [[easy-anti-cheat]] platform-trust research.

## Links

- Repo: https://github.com/Acourd/eac-ubuntu-nvidia

## Related

[[nv-guardian]] · [[eac-compliance]] · [[cachyos-eac-secure-boot]] · [[gentoo-eac-v2-fortnite]] · [[epic-fortnite-opensuse]] · [[nixos-eac]] · [[fortnite-ac-reversal]] · [[easy-anti-cheat]] · [[overviews/anti-cheat]]