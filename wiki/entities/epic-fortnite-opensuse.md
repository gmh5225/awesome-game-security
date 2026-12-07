---
title: epic-fortnite-opensuse
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/nhaas11__epic-fortnite-opensuse.md
updated: 2026-12-07
confidence: medium
---

# epic-fortnite-opensuse

**epic-fortnite-opensuse** (nhaas11) is a **Bash** automation script for **openSUSE Tumbleweed** that prepares the host to run **Fortnite** through Epic’s official Linux launcher **AppImage** while meeting **Easy Anti-Cheat** platform requirements—compliance-oriented setup, not cheat development or bypass workflows. (source: wiki/sources/descriptions/nhaas11__epic-fortnite-opensuse.md)

## Automation scope

The script walks dependency installation, certificate fixes, a one-time launcher **OpenSSL** workaround, **SELinux** adjustments during EAC setup, **Secure Boot** verification, and **systemd-boot** kernel command-line options such as **lockdown integrity** and **IOMMU** settings EAC expects. Each step is checked before changes are applied, with per-item status reporting; GPU drivers are detected for compatibility with kernel lockdown. Undo paths cover kernel parameters and controller-library tweaks. (source: wiki/sources/descriptions/nhaas11__epic-fortnite-opensuse.md)

## Positioning

Targets players and researchers who want a **reproducible Linux** path that satisfies anti-cheat policy rather than modifying protection. Sits beside other **EAC Linux v2** unsupported-distro guides [[gentoo-eac-v2-fortnite]], [[easyanticheat-voidlinux]], [[eacv2-artix-linux]], Nix stacks [[nixos-eac]] / [[eac-nix]] / [[nix-cachyos-eac]], and auditors [[eac-compliance]] within [[easy-anti-cheat]] platform-trust research.

## Links

- Repo: https://github.com/nhaas11/epic-fortnite-opensuse

## Related

[[gentoo-eac-v2-fortnite]] · [[easyanticheat-voidlinux]] · [[eacv2-artix-linux]] · [[nixos-eac]] · [[eac-compliance]] · [[fortnite-ac-reversal]] · [[eac-eos-fortnite-analysis]] · [[easy-anti-cheat]] · [[overviews/anti-cheat]]