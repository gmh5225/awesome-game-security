---
title: nix-cachyos-eac
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/TXG0Fk3__nix-cachyos-eac.md
updated: 2026-12-06
confidence: medium
---

# nix-cachyos-eac

**nix-cachyos-eac** (TXG0Fk3) is a **self-updating Nix flake** that packages the **CachyOS Easy Anti-Cheat Linux v2** stack for **x86_64-linux NixOS**. It pulls pre-signed EAC-compatible kernel builds and related artifacts from CachyOS mirrors while preserving **PE Authenticode** and **kernel module signatures**, and ships Epic Games’ **`easyanticheat_eos`** helper as a **systemd on-demand** service. (source: wiki/sources/descriptions/TXG0Fk3__nix-cachyos-eac.md)

## Implementation and integration

Flakes, overlays, and **NixOS modules** (Nix) plus a **Python updater** sync pinned versions and **SRI hashes** from CachyOS package databases and Epic’s CDN. Operators integrate via flake inputs and overlays to swap in the EAC kernel package set, signed **systemd-boot**, CA certificates, and optional **lockdown-aware** EOS service configuration—declarative, reproducible EAC trust-chain alignment, not bypass. (source: wiki/sources/descriptions/TXG0Fk3__nix-cachyos-eac.md)

## Positioning

Complements experimental boot-path flake [[eac-nix]], Lanzaboote-integrated module [[nixos-eac]], and distro guides [[cachyos-eac-secure-boot]], [[gentoo-eac-v2-fortnite]], [[easyanticheat-voidlinux]], [[eacv2-artix-linux]], and compliance auditing [[eac-compliance]] within the **NixOS EAC Linux v2** lane beside [[easy-anti-cheat]].

## Links

- Repo: https://github.com/txg0fk3/nix-cachyos-eac

## Related

[[eac-nix]] · [[nixos-eac]] · [[cachyos-eac-secure-boot]] · [[eac-compliance]] · [[gentoo-eac-v2-fortnite]] · [[easyanticheat-voidlinux]] · [[eacv2-artix-linux]] · [[easy-anti-cheat]] · [[overviews/anti-cheat]]