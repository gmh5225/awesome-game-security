---
title: FronchGuard
kind: entity
topics: [anti-cheat, game:cs1.6]
sources:
  - wiki/sources/descriptions/kowsky2020__FronchGuard.md
updated: 2027-01-01
confidence: medium
---

# FronchGuard

**FronchGuard** ([kowsky2020/FronchGuard](https://github.com/kowsky2020/FronchGuard)) is an independent **client-server anti-cheat** for **Counter-Strike 1.6**. It pairs a free Windows player client with device and integrity checks, server-side admission, and a Central service. The README lists it as an open-source client-server anti-cheat for CS 1.6 with Windows client checks, server admission, and a central service. (source: wiki/sources/descriptions/kowsky2020__FronchGuard.md)

The project is aimed at CS 1.6 communities that want fair-play dedicated servers with authentication, integrity checks, and operator-managed player authorization.

## Components

- **Windows player client, launcher, and updater** — account login, signed update checking, module and resource scanning, and integrity reporting that includes **TPM**, **code-integrity**, and **measured-boot** related checks.
- **Linux dedicated-server stack** — a **C++ Metamod/ReHLDS** native bridge plus a **Rust Auth** layer for admission and evidence.
- **Ubuntu Central tools** — Python services for the Central gateway, player portal, PKI enrollment, and operator utilities.

Treat client integrity reports as platform-trust evidence, keep Central-service and admission-path health separate from player misconduct, and review operator authorization before sanctions. Pair rollout with [[detector-operations]]. (source: wiki/sources/descriptions/kowsky2020__FronchGuard.md)

## Positioning

Sits beside other CS 1.6 community anti-cheat surfaces such as [[sparta-sscheck]] (server-side screenshot validation), local scanners such as [[gnao20-scaner-cs-1-6-cheatsweep-0-0-1-4]], and commercial CS 1.6 platform AC research such as [[gameguard-re]]. The dedicated-server side depends on the ReHLDS / GoldSrc host lane documented in [[rehlds]] and [[regamedll-cs]].

## Links

- Repo: https://github.com/kowsky2020/FronchGuard

## Related

[[overviews/anti-cheat]] · [[detector-operations]] · [[sparta-sscheck]] · [[gnao20-scaner-cs-1-6-cheatsweep-0-0-1-4]] · [[cheatsweep]] · [[gameguard-re]] · [[rehlds]] · [[regamedll-cs]] · [[hvci]]
