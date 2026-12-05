---
title: TECNO BG6 Root (daniil43ru)
kind: entity
topics: [mobile-security, reverse-engineering]
sources:
  - wiki/sources/descriptions/daniil43ru__tecno-bg6-root.md
updated: 2026-12-05
confidence: medium
---

# TECNO BG6 Root (daniil43ru)

Step-by-step **runbook and automation** for bootloader unlock and **Magisk root** on **TECNO Spark Go 2024 (BG6)** — **Unisoc UMS9230**, **Android 13**. Documents **BootROM-based unlock** via the public Unisoc **CVE-2022-38694** chain with **spd_dump** and **FDL** loaders, partition backup, and fastboot flashing. A device-specific constraint requires patching the **`boot_a`** slot while **preserving the stock OEM vbmeta blob and AVB hash footer** inside a full **64 MiB** image to avoid bootloops. (source: wiki/sources/descriptions/daniil43ru__tecno-bg6-root.md)

## Tooling

| Component | Role |
|-----------|------|
| Python / Bash scripts | Boot image assembly, fastboot flash, BootROM restore |
| spd_dump + FDL | BootROM unlock chain |
| Magisk | Patched boot for root |
| Termux / **tsu** | On-device rooted shell workflow |
| HTTP proxy helper | Termux reverse-tethering for lab connectivity |

Targets mobile reverse engineers and security researchers who need a **documented, repeatable** root path on this handset for low-level analysis, tooling, and rooted Termux environments.

## Positioning

**Cheat / Android Bootloader Bypass** — complements Qualcomm EDL chains such as [[oppo-r9sk-root]], Pixel tooling such as [[pixel-flasher]], and AVB bypass references such as [[qualcomm-avb-exploit-poc]] with a **Unisoc BootROM** document for budget TECNO hardware. Pair **vbmeta/AVB layout** notes with [[mobile-trust-boundaries]] when generalizing Magisk boot patching across OEM partition sizes.

## Links

- Repo: https://github.com/daniil43ru/tecno-bg6-root

## Related

[[overviews/mobile-security]] · [[overviews/reverse-engineering]] · [[magisk]] · [[termux-app]] · [[mobile-trust-boundaries]] · [[research-rigor]] · [[oppo-r9sk-root]] · [[pixel-flasher]]