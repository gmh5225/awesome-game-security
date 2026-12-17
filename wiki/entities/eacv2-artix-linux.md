---
title: eacv2-artix-linux
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/Darkcere__eacv2-artix-linux.md
updated: 2026-12-04
confidence: medium
---

# eacv2-artix-linux

**eacv2-artix-linux** (Darkcere) is a hands-on **Artix Linux** guide and script suite for running **Easy Anti-Cheat Linux v2** on a minimal-init distribution while keeping a normal Artix kernel on the default boot path—legitimate host alignment and compatibility research for advanced users, not anti-cheat bypass. (source: wiki/sources/descriptions/Darkcere__eacv2-artix-linux.md)

## Dual boot path

Walks through downloading and **GPG-verifying** signed **CachyOS EAC kernel** packages, enrolling **Secure Boot** keys with **sbctl**, and registering a separate **UEFI** entry via **systemd-boot** that boots the EAC kernel on demand—mirroring split-kernel workflows in [[cachyos-eac-secure-boot]] on Artix with **pacman**, **mkinitcpio**, and **efibootmgr** tooling. (source: wiki/sources/descriptions/Darkcere__eacv2-artix-linux.md)

## Init and Epic EAC service plumbing

**dinit** is the primary path: a Unix **socket listener**, a minimal **`systemctl`-compatible shim**, and wiring for Epic’s Linux EAC installer without a full **systemd** stack. Optional service definitions cover **runit**, **OpenRC**, and **s6** for related minimal-init layouts—overlapping the OpenRC adapter pattern in [[gentoo-eac-v2-fortnite]] and runit shims in [[easyanticheat-voidlinux]]. (source: wiki/sources/descriptions/Darkcere__eacv2-artix-linux.md)

## Positioning

Parallels other **unsupported-distro** EAC Linux v2 integration maps ([[gentoo-eac-v2-fortnite]], [[easyanticheat-voidlinux]], [[eac-nix]]) with an **Artix + dinit** focus beside Arch compliance tooling [[eac-compliance]] and CachyOS distributor docs [[cachyos-eac-secure-boot]]—platform-trust study, not bypass.

## Links

- Repo: https://github.com/Darkcere/eacv2-artix-linux

## Related

[[cachyos-eac-secure-boot]] · [[eac-compliance]] · [[easyanticheat-voidlinux]] · [[gentoo-eac-v2-fortnite]] · [[eac-nix]] · [[tuxgate]] · [[easy-anti-cheat]] · [[easyanticheat-nosystemd]] · [[overviews/anti-cheat]]