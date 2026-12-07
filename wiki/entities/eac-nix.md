---
title: eac-nix
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/d1shburn__eac-nix.md
updated: 2026-12-04
confidence: medium
---

# eac-nix

**eac-nix** (d1shburn) is an experimental **NixOS flake and module** that adds a separate, opt-in boot path for **Easy Anti-Cheat Linux v2** using **CachyOS-signed** kernels, boot loaders, and optional **NVIDIA** stacks—aimed at reproducible, security-sensitive Linux gaming (e.g. Fortnite) within vendor attestation requirements rather than bypassing them. (source: wiki/sources/descriptions/d1shburn__eac-nix.md)

## Boot and trust chain

Deploys a dedicated gaming configuration beside a normal NixOS system. Nix plus shell/Python tooling pins and verifies **CachyOS release keys**, the **EAC certificate authority**, and **kernel module signatures** under **UEFI Secure Boot**. Expects **TPM 2.0** measured boot and **IOMMU**. An **ESP installer** stages signed kernel and initrd images without rewriting firmware variables by default. (source: wiki/sources/descriptions/d1shburn__eac-nix.md)

## Positioning

Parallels distro-specific EAC Linux v2 stacks [[gentoo-eac-v2-fortnite]], [[easyanticheat-voidlinux]], and guides [[cachyos-eac-secure-boot]], [[eac-compliance]], with complementary Nix flakes [[nix-cachyos-eac]] (CachyOS mirror packaging + self-update), [[nixos-eac]] (Lanzaboote-aware module + build-time EAC policy checks), and this repo’s **declarative NixOS** boot-path map—compliant platform-trust study, not bypass.

## Links

- Repo: https://github.com/d1shburn/eac-nix

## Related

[[nix-cachyos-eac]] · [[nixos-eac]] · [[cachyos-eac-secure-boot]] · [[eac-compliance]] · [[easyanticheat-voidlinux]] · [[gentoo-eac-v2-fortnite]] · [[tuxgate]] · [[easy-anti-cheat]] · [[overviews/anti-cheat]]