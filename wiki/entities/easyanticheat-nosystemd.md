---
title: EasyAntiCheat-nosystemd
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/Crafer32__EasyAntiCheat-nosystemd.md
updated: 2026-12-17
confidence: medium
---

# EasyAntiCheat-nosystemd

**EasyAntiCheat-nosystemd** (Crafer32) is a compatibility tool that enables playing games secured with **Easy Anti-Cheat (EAC) Linux v2** on non-systemd Linux distributions such as **Void Linux**, **Devuan**, and **Artix**. It provides custom C and shell shims to mimic systemd socket-activation and fake the `systemctl` utility for Epic's installer, mapping service controls to alternative init systems like runit, sysvinit, or OpenRC. (source: wiki/sources/descriptions/Crafer32__EasyAntiCheat-nosystemd.md)

## Compatibility shims and socket-activation

Since Epic's EAC Linux v2 service expects a systemd-based environment, the project implements:
- Custom **C-based socket activation** wrappers to emulate the UNIX socket `easyanticheat_eos` that the game client communicates with.
- A **fake `systemctl` tool** that intercepts service controls and redirects them to alternative init systems (e.g., **runit**, **sysvinit**, or **OpenRC**).
- Modifies the **libelogind** library to satisfy `libsystemd` dependencies. (source: wiki/sources/descriptions/Crafer32__EasyAntiCheat-nosystemd.md)

## Kernel trust and Secure Boot

To satisfy EAC's platform trust requirements on unsupported distributions, the project automates the installation of trusted signed kernels (such as the CachyOS EAC kernel) and configures **Secure Boot** enrollment—mirroring split-kernel and secure-boot workflows found in [[cachyos-eac-secure-boot]] and [[easyanticheat-voidlinux]]. (source: wiki/sources/descriptions/Crafer32__EasyAntiCheat-nosystemd.md)

## Positioning

This utility focuses on general non-systemd distributions, expanding upon the Void-specific [[easyanticheat-voidlinux]] stack (also by Crafer32) and Artix-specific [[eacv2-artix-linux]] guide. It aims at compatibility and platform integrity research to enable Linux gaming on alternative operating systems, not bypassing anti-cheat protections.

## Links

- Repo: https://github.com/Crafer32/EasyAntiCheat-nosystemd

## Related

[[easy-anti-cheat]] · [[easyanticheat-voidlinux]] · [[eacv2-artix-linux]] · [[cachyos-eac-secure-boot]] · [[gentoo-eac-v2-fortnite]] · [[eac-nix]] · [[tuxgate]] · [[overviews/anti-cheat]]
