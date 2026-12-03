---
title: param02
kind: entity
topics: [mobile-security, reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/antiyro__param02.md
updated: 2026-12-03
confidence: medium
---

# param02

Experimental toolkit for **recent Samsung Qualcomm** phones that routes a clean cold power-on into **TWRP recovery** instead of Android, giving headless or bench devices a dependable path back to **root adb** after a power cycle when the OS will not boot. (source: wiki/sources/descriptions/antiyro__param02.md)

## Mechanism

| Piece | Role |
|-------|------|
| Vendor `param` | Arms byte 0 to **0x02** so the bootloader selects recovery |
| Init wrapper | Tiny static C wrapper injected into the user's own boot-image dump; re-asserts the selector early each boot without delaying normal startup |
| `paramctl` | POSIX shell utility for backup, status, arm, disarm with bootloader allowlisting |
| Boot patcher | Python tooling to place the wrapper in a boot-image dump |

Builds target **aarch64** with **Zig** or the **Android NDK**; host tests and **QEMU** VM scenarios validate wrapper and `paramctl` behavior. Strong emphasis on **partition backups** and **bricking risk** on untested models—intended for firmware researchers and device-lab operators on **unlocked Samsung** hardware.

## Links

- Repo: https://github.com/antiyro/param02

## Related

[[overviews/mobile-security]] · [[overviews/game-hacking]] · [[ani-device-tree-forge]] · [[root-my-galaxy]] · [[awesome-android-security]] · [[2026-all-brands-bootloader-unlock-status]] · [[pixel-flasher]] · [[flashkit]]