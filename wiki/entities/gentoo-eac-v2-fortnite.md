---
title: Gentoo-EAC-v2-Fortnite
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/firesand__Gentoo-EAC-v2-Fortnite.md
updated: 2026-12-04
confidence: medium
---

# gentoo-eac-v2-fortnite

**Gentoo-EAC-v2-Fortnite** (firesand) is a Gentoo-focused guide and Bash automation suite for running **Fortnite** on Linux while meeting **Easy Anti-Cheat (EAC) Linux v2** boot-chain and service requirements—without spoofing or patching anti-cheat. Documented compliant host alignment for advanced users and game-security researchers on an unsupported distribution. (source: wiki/sources/descriptions/firesand__Gentoo-EAC-v2-Fortnite.md)

## Dual boot entry

Adds a separate firmware boot entry that chains **CachyOS-published, Epic-recognized** signed **systemd-boot**, **linux-cachyos-eac** kernel, and optional **NVIDIA** modules into an otherwise unchanged Gentoo root. Uses **dracut** initramfs, **Secure Boot** key management via **sbctl**, and verification scripts that audit **TPM**, **IOMMU**, and signature state. (source: wiki/sources/descriptions/firesand__Gentoo-EAC-v2-Fortnite.md)

## OpenRC service adapter

On **OpenRC** systems, exposes Epic’s standalone **EAC EOS** daemon through OpenRC init scripts plus minimal **`systemctl`** and **`systemd-run`** shims and **elogind** library wiring. Python-based self-tests exercise the service plumbing. (source: wiki/sources/descriptions/firesand__Gentoo-EAC-v2-Fortnite.md)

## Positioning

Parallels Void Linux [[easyanticheat-voidlinux]] (runit shims) with a **Gentoo + OpenRC** integration map beside distributor guides [[cachyos-eac-secure-boot]], Arch [[eac-compliance]], and probe tools [[tuxgate]]—legitimate platform trust study, not bypass.

## Links

- Repo: https://github.com/firesand/Gentoo-EAC-v2-Fortnite

## Related

[[cachyos-eac-secure-boot]] · [[eac-compliance]] · [[easyanticheat-voidlinux]] · [[tuxgate]] · [[fortnite-ac-reversal]] · [[eac-eos-fortnite-analysis]] · [[easy-anti-cheat]] · [[overviews/anti-cheat]]