---
title: EasyAntiCheat-voidlinux
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/Crafer32__EasyAntiCheat-voidlinux.md
updated: 2026-12-03
confidence: medium
---

# EasyAntiCheat-voidlinux

Unofficial **Void Linux** automation (Crafer32) for running **Easy Anti-Cheat Linux v2** titles such as **Fortnite** on a rolling distro Epic does not support—Void lacks Epic’s expected **signed trusted kernel** and **systemd** service model. Legitimate host-alignment and compatibility research, not anti-cheat bypass. (source: wiki/sources/descriptions/Crafer32__EasyAntiCheat-voidlinux.md)

## Boot and kernel path

Shell installers fetch and verify **CachyOS EAC kernel** packages, enroll the **CachyOS EAC CA** into **Secure Boot** (`db`), and register a dedicated boot entry with kernel command-line options EAC expects—mirroring distributor EAC-kernel workflows such as [[cachyos-eac-secure-boot]] on a non-systemd layout. (source: wiki/sources/descriptions/Crafer32__EasyAntiCheat-voidlinux.md)

## Service compatibility shims

Downloads Epic’s official EAC installer and supplies Void-side adapters: **elogind** exposed as `libsystemd`, a small **C socket activator** for the `easyanticheat_eos` Unix socket, and a restricted **fake `systemctl`** that maps Epic installer calls to **runit** supervision. (source: wiki/sources/descriptions/Crafer32__EasyAntiCheat-voidlinux.md)

## Pre-play diagnostics

Root-run **`eac-check`** Python script audits **Secure Boot**, **TPM 2.0**, **IOMMU**, **lockdown**, module signing, **kexec**, TPM boot-certificate events, and the EAC Unix socket before launch—overlapping sysfs-oriented checks in [[eac-compliance]] and probe-style mapping in [[tuxgate]]. (source: wiki/sources/descriptions/Crafer32__EasyAntiCheat-voidlinux.md)

## Caveats

Epic may treat the setup as **unsupported**; account sanctions are possible. Complements Arch-focused [[eac-compliance]] and Riot-oriented [[tuxgate]] with an unsupported-distro **systemd→runit** integration map for EAC Linux v2 platform requirements.

## Links

- Repo: https://github.com/crafer32/easyanticheat-voidlinux

## Related

[[cachyos-eac-secure-boot]] · [[eac-compliance]] · [[tuxgate]] · [[are-we-anti-cheat-yet]] · [[ac-compat-research]] · [[easy-anti-cheat]] · [[easyanticheat-nosystemd]] · [[overviews/anti-cheat]]