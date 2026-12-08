---
title: nixos-eac
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/jaxxen-dev__nixos-eac.md
updated: 2026-12-07
confidence: medium
---

# nixos-eac

**nixos-eac** (jaxxen-dev) is a **NixOS flake/module** that helps a NixOS host satisfy **Easy Anti-Cheat Linux v2** requirements so protected titles can run legitimately. It builds a separate **EAC-oriented system** from the operator's configuration—**CachyOS-signed** kernel and **signed systemd-boot**, verified against the **CachyOS EAC certificate authority**—and boots that environment alongside a normal **Lanzaboote**-based installation. (source: wiki/sources/descriptions/jaxxen-dev__nixos-eac.md)

## Integration and policy

Written in **Nix**, the module wires **Lanzaboote**, **UEFI Secure Boot**, **TPM 2.0**, and **IOMMU** expectations into the EAC boot path and **fails the build** when settings would violate EAC policy. Utilities **`eac-setup`**, **`eac-boot`**, and **`eac-status`** guide enrollment, one-shot or default EAC boots, and runtime compliance checks—operator-focused compliant Linux gaming, not cheat development or bypass workflows. (source: wiki/sources/descriptions/jaxxen-dev__nixos-eac.md)

## Positioning

Sits beside other **NixOS EAC Linux v2** stacks [[eac-nix]], [[nix-cachyos-eac]], Fortnite launch/FPS guide [[fortnite-linux-fps-guide]], and distro guides [[cachyos-eac-secure-boot]], [[gentoo-eac-v2-fortnite]], [[easyanticheat-voidlinux]], [[eacv2-artix-linux]], and auditing [[eac-compliance]] within [[easy-anti-cheat]] platform-trust research.

## Links

- Repo: https://github.com/jaxxen-dev/nixos-eac

## Related

[[eac-nix]] · [[nix-cachyos-eac]] · [[fortnite-linux-fps-guide]] · [[cachyos-eac-secure-boot]] · [[eac-compliance]] · [[gentoo-eac-v2-fortnite]] · [[easyanticheat-voidlinux]] · [[eacv2-artix-linux]] · [[easy-anti-cheat]] · [[overviews/anti-cheat]]